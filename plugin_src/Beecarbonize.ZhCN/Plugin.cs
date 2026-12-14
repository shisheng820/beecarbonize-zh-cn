using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.RegularExpressions;
using BepInEx;
using BepInEx.Configuration;
using BepInEx.Logging;
using HarmonyLib;
using I2.Loc;
using Newtonsoft.Json.Linq;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TextCore;
using UnityEngine.TextCore.LowLevel;
using UnityEngine.UI;

namespace Beecarbonize.ZhCN
{
    [BepInPlugin(PluginGuid, PluginName, PluginVersion)]
    public class ZhCNPlugin : BaseUnityPlugin
    {
        public const string PluginGuid = "com.beecarbonize.zhcn";
        public const string PluginName = "Beecarbonize Simplified Chinese Localization";
        public const string PluginVersion = "3.0.0";

        internal static ManualLogSource Log;
        internal static ZhCNPlugin Instance;
        internal static string PluginDir;

        internal static ConfigEntry<bool> AutoSelectChineseFirstRun;
        internal static ConfigEntry<float> DisplayFontScale;
        internal static ConfigEntry<float> DisplayFontBaselineOffset;
        internal static ConfigEntry<float> BodyFontScale;
        internal static ConfigEntry<float> BodyFontBaselineOffset;

        internal static readonly Dictionary<string, string> I2Terms = new Dictionary<string, string>(StringComparer.Ordinal);
        internal static readonly Dictionary<string, string> I2TermsCI = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        internal static readonly Dictionary<string, Tuple<string, string>> ExtraTerms = new Dictionary<string, Tuple<string, string>>(StringComparer.Ordinal);
        internal static readonly Dictionary<string, string> UiOverrides = new Dictionary<string, string>(StringComparer.Ordinal);
        internal static string PreloadCharacters = "";

        private static TMP_FontAsset _displayNormalFallback;
        private static TMP_FontAsset _displayOutlineFallback;
        private static TMP_FontAsset _bodyFallback;
        private static bool _fontsCreated;
        private static bool _firstRunHandled;
        private static bool _autoTestStarted;
        private static bool _isInjecting;
        private static readonly HashSet<LanguageSourceData> InjectedSources = new HashSet<LanguageSourceData>();
        private static ZhCNRunner _runner;

        private Harmony _harmony;

        private void Awake()
        {
            Instance = this;
            Log = Logger;
            PluginDir = Path.GetDirectoryName(Info.Location) ?? Paths.PluginPath;

            AutoSelectChineseFirstRun = Config.Bind("General", "AutoSelectChineseFirstRun", true, "首次安装补丁启动时自动切换为简体中文");
            DisplayFontScale = Config.Bind("Typography", "DisplayFontScale", 0.90f, "标题/卡牌圆体（霞鹜漫黑）相对原版 Mix Sassitude 的字号缩放");
            DisplayFontBaselineOffset = Config.Bind("Typography", "DisplayFontBaselineOffset", -1.2f, "标题/卡牌圆体（霞鹜漫黑）基线微调");
            BodyFontScale = Config.Bind("Typography", "BodyFontScale", 0.86f, "正文/百科黑体（思源黑体 SC）相对原版 Inconsolata-SemiBold 的字号缩放");
            BodyFontBaselineOffset = Config.Bind("Typography", "BodyFontBaselineOffset", -0.8f, "正文/百科黑体（思源黑体 SC）基线微调");

            LoadExternalDictionary();

            _harmony = new Harmony(PluginGuid);
            ApplyHarmonyPatches();

            SceneManager.sceneLoaded += OnSceneLoaded;
            Application.quitting += OnApplicationQuitting;

            // Dedicated DontDestroyOnLoad runner so coroutines & F11 hotkey persist across all scene loads in Unity 6
            GameObject runnerGo = new GameObject("Beecarbonize_ZhCN_Runner");
            DontDestroyOnLoad(runnerGo);
            _runner = runnerGo.AddComponent<ZhCNRunner>();

            // If LocalizationManager already initialized before plugin Awake, inject immediately
            try
            {
                LocalizationManager.InitializeIfNeeded();
                InjectAllSources();
            }
            catch (Exception ex)
            {
                Log.LogWarning($"Initial I2 check deferred: {ex.Message}");
            }

            Log.LogInfo($"{PluginName} v{PluginVersion} loaded successfully (Unity {Application.unityVersion}).");
        }

        private void Update()
        {
            if (Input.GetKeyDown(KeyCode.F11))
            {
                string shotDir = Path.Combine(Paths.GameRootPath, "Screenshots_ZhCN");
                Directory.CreateDirectory(shotDir);
                string file = Path.Combine(shotDir, $"beecarbonize_{DateTime.Now:yyyyMMdd_HHmmss}.png");
                ScreenCapture.CaptureScreenshot(file);
                Log.LogInfo($"Captured screenshot: {file}");
            }
        }

        internal static bool IsChineseActive()
        {
            try
            {
                string code = LocalizationManager.CurrentLanguageCode;
                if (!string.IsNullOrEmpty(code) && code.StartsWith("zh", StringComparison.OrdinalIgnoreCase))
                    return true;
                string lang = LocalizationManager.CurrentLanguage;
                return !string.IsNullOrEmpty(lang) && lang.IndexOf("Chinese", StringComparison.OrdinalIgnoreCase) >= 0;
            }
            catch
            {
                return false;
            }
        }

        internal static string GetUiOverride(string key, string defaultVal)
        {
            return UiOverrides.TryGetValue(key, out string v) && !string.IsNullOrEmpty(v) ? v : defaultVal;
        }

        private static void LoadExternalDictionary()
        {
            string jsonPath = Path.Combine(PluginDir, "zh_CN_terms.json");
            if (!File.Exists(jsonPath))
            {
                Log.LogError($"Missing external dictionary file: {jsonPath}");
                return;
            }

            string raw = File.ReadAllText(jsonPath, Encoding.UTF8);
            JObject root = JObject.Parse(raw);

            I2Terms.Clear();
            I2TermsCI.Clear();
            if (root["i2_terms"] is JObject termsObj)
            {
                foreach (var prop in termsObj.Properties())
                {
                    string val = prop.Value?.ToString() ?? "";
                    I2Terms[prop.Name] = val;
                    I2TermsCI[prop.Name] = val;
                }
            }

            ExtraTerms.Clear();
            if (root["extra_i2_terms"] is JObject extraObj)
            {
                foreach (var prop in extraObj.Properties())
                {
                    string en = prop.Value?["en"]?.ToString() ?? prop.Name;
                    string zh = prop.Value?["zh"]?.ToString() ?? "";
                    ExtraTerms[prop.Name] = Tuple.Create(en, zh);
                }
            }

            UiOverrides.Clear();
            if (root["ui_overrides"] is JObject uiObj)
            {
                foreach (var prop in uiObj.Properties())
                {
                    UiOverrides[prop.Name] = prop.Value?.ToString() ?? "";
                }
            }

            var charSet = new HashSet<char>(root["preload_characters"]?.ToString() ?? "");
            foreach (string v in I2Terms.Values)
            {
                if (!string.IsNullOrEmpty(v))
                    foreach (char c in v) charSet.Add(c);
            }
            foreach (var tup in ExtraTerms.Values)
            {
                if (!string.IsNullOrEmpty(tup?.Item2))
                    foreach (char c in tup.Item2) charSet.Add(c);
            }
            foreach (string v in UiOverrides.Values)
            {
                if (!string.IsNullOrEmpty(v))
                    foreach (char c in v) charSet.Add(c);
            }
            PreloadCharacters = new string(charSet.OrderBy(c => c).ToArray());
            Log.LogInfo($"Loaded external dictionary: {I2Terms.Count} I2 terms, {ExtraTerms.Count} extra terms, {UiOverrides.Count} UI overrides, {PreloadCharacters.Length} preload glyphs.");
        }

        internal static void InjectAllSources()
        {
            if (_isInjecting) return;
            if (LocalizationManager.Sources == null || LocalizationManager.Sources.Count == 0)
                return;

            _isInjecting = true;
            try
            {
                int totalInjected = 0;
                foreach (LanguageSourceData source in LocalizationManager.Sources)
                {
                    if (source == null || InjectedSources.Contains(source)) continue;
                    int count = InjectIntoSource(source);
                    if (count > 0)
                    {
                        InjectedSources.Add(source);
                        totalInjected += count;
                    }
                }

                if (!_firstRunHandled && (totalInjected > 0 || InjectedSources.Count > 0))
                {
                    _firstRunHandled = true;
                    const string prefKey = "Beecarbonize_ZhCN_v3_DefaultApplied";
                    if (AutoSelectChineseFirstRun.Value && PlayerPrefs.GetInt(prefKey, 0) == 0)
                    {
                        PlayerPrefs.SetInt(prefKey, 1);
                        PlayerPrefs.Save();
                        LocalizationManager.SetLanguageAndCode("Chinese (Simplified)", "zh", true, true);
                        Log.LogInfo("First-run default language set to Chinese (Simplified) [zh].");
                    }
                    else if (IsChineseActive())
                    {
                        LocalizationManager.SetLanguageAndCode("Chinese (Simplified)", "zh", true, true);
                    }
                }
            }
            finally
            {
                _isInjecting = false;
            }
        }

        private static int InjectIntoSource(LanguageSourceData source)
        {
            // Disable background Google Live Sync so remote 5-language spreadsheet cannot wipe our 6th 'zh' column
            source.GoogleUpdateFrequency = LanguageSourceData.eGoogleUpdateFrequency.Never;

            int zhIdx = source.GetLanguageIndexFromCode("zh", false, false);
            if (zhIdx < 0)
            {
                source.AddLanguage("Chinese (Simplified)", "zh");
                zhIdx = source.GetLanguageIndexFromCode("zh", false, false);
            }
            if (zhIdx < 0 || source.mLanguages == null)
            {
                Log.LogError("Failed to add 'zh' language to LanguageSourceData!");
                return 0;
            }

            // Ensure language is enabled (Flags == 0)
            source.mLanguages[zhIdx].Flags = 0;
            int langCount = source.mLanguages.Count;

            int updated = 0;
            foreach (TermData td in source.mTerms)
            {
                if (td == null) continue;
                EnsureArraySize(ref td.Languages, langCount);
                EnsureArraySize(ref td.Flags, langCount);

                if (I2Terms.TryGetValue(td.Term, out string zh) || I2TermsCI.TryGetValue(td.Term, out zh))
                {
                    td.Languages[zhIdx] = zh;
                    updated++;
                }
                else if (string.IsNullOrEmpty(td.Languages[zhIdx]) && td.Languages.Length > 0)
                {
                    td.Languages[zhIdx] = td.Languages[0];
                }
            }

            // Add upstream developer missing keys (e.g. tutorials/tip_people_starving2, Production, help/*)
            foreach (var kv in ExtraTerms)
            {
                TermData td = source.GetTermData(kv.Key, false);
                if (td == null)
                {
                    td = source.AddTerm(kv.Key, eTermType.Text, false);
                }
                if (td != null)
                {
                    EnsureArraySize(ref td.Languages, langCount);
                    EnsureArraySize(ref td.Flags, langCount);
                    if (string.IsNullOrEmpty(td.Languages[0]))
                    {
                        for (int i = 0; i < langCount; i++)
                        {
                            if (i != zhIdx && string.IsNullOrEmpty(td.Languages[i]))
                                td.Languages[i] = kv.Value.Item1;
                        }
                    }
                    td.Languages[zhIdx] = kv.Value.Item2;
                    updated++;
                }
            }

            source.UpdateDictionary(true);
            Log.LogInfo($"Injected {updated} Chinese terms into I2 source (langIndex={zhIdx}/{langCount}).");
            return updated;
        }

        private static void EnsureArraySize<T>(ref T[] arr, int targetLen)
        {
            if (arr == null)
            {
                arr = new T[targetLen];
            }
            else if (arr.Length < targetLen)
            {
                Array.Resize(ref arr, targetLen);
            }
        }

        private void OnSceneLoaded(Scene scene, LoadSceneMode mode)
        {
            try
            {
                InjectAllSources();
                SetupChineseFallbackFonts();
                RefreshAllActiveTextsInScene();
                RefreshSettingsToggleLabels();

                string[] args = Environment.GetCommandLineArgs();
                if (!_autoTestStarted && args.Any(a => string.Equals(a, "--zhcn-quittest", StringComparison.OrdinalIgnoreCase)))
                {
                    _autoTestStarted = true;
                    if (_runner != null)
                        _runner.StartCoroutine(QuickQuitRoutine());
                }
                else if (!_autoTestStarted && args.Any(a => string.Equals(a, "--zhcn-autotest-en", StringComparison.OrdinalIgnoreCase)))
                {
                    _autoTestStarted = true;
                    if (_runner != null)
                        _runner.StartCoroutine(AutoVerificationRoutine(englishBeforeMode: true));
                    else
                        StartCoroutine(AutoVerificationRoutine(englishBeforeMode: true));
                }
                else if (!_autoTestStarted && args.Any(a => string.Equals(a, "--zhcn-autotest", StringComparison.OrdinalIgnoreCase)))
                {
                    _autoTestStarted = true;
                    if (_runner != null)
                        _runner.StartCoroutine(AutoVerificationRoutine(englishBeforeMode: false));
                    else
                        StartCoroutine(AutoVerificationRoutine(englishBeforeMode: false));
                }
            }
            catch (Exception ex)
            {
                Log.LogError($"OnSceneLoaded({scene.name}) error: {ex}");
            }
        }

        internal static void SetupChineseFallbackFonts()
        {
            string displayPath = Path.Combine(PluginDir, "fonts", "LXGWMarkerGothic-Regular.ttf");
            string bodyPath = Path.Combine(PluginDir, "fonts", "SourceHanSansHWSC-Regular.otf");

            if (!File.Exists(displayPath) || !File.Exists(bodyPath))
            {
                Log.LogError($"Open-source font files missing! Expected:\n  {displayPath}\n  {bodyPath}");
                return;
            }

            TMP_FontAsset[] allFonts = UnityEngine.Resources.FindObjectsOfTypeAll<TMP_FontAsset>();
            TMP_FontAsset sassitudeNormal = allFonts.FirstOrDefault(f => f != null && f.name == "Mix Sassitude_CZ (1) SDF");
            TMP_FontAsset sassitudeOutline = allFonts.FirstOrDefault(f => f != null && f.name == "Mix Sassitude_CZ_SDF_outline");
            TMP_FontAsset inconsolata = allFonts.FirstOrDefault(f => f != null && f.name == "Inconsolata-SemiBold SDF");

            if (!_fontsCreated)
            {
                _fontsCreated = true;

                // 1. Display Rounded Marker Font (LXGW Marker Gothic, SIL OFL 1.1) -> pairs with Mix Sassitude (51pt, padding 5)
                _displayNormalFallback = CreateConfiguredFallbackFont(
                    displayPath,
                    "LXGWMarkerGothic-SDF-Normal",
                    samplingPointSize: 51,
                    atlasPadding: 5,
                    scale: DisplayFontScale.Value,
                    baselineOffset: DisplayFontBaselineOffset.Value,
                    targetLineHeight: 64.413f);

                // 2. Display Rounded Marker Outlined Font -> pairs with Mix Sassitude_CZ_SDF_outline
                _displayOutlineFallback = CreateConfiguredFallbackFont(
                    displayPath,
                    "LXGWMarkerGothic-SDF-Outline",
                    samplingPointSize: 51,
                    atlasPadding: 5,
                    scale: DisplayFontScale.Value,
                    baselineOffset: DisplayFontBaselineOffset.Value,
                    targetLineHeight: 64.413f);

                // 3. Body Modern Sans Font (Source Han Sans HW SC, SIL OFL 1.1) -> pairs with Inconsolata-SemiBold
                _bodyFallback = CreateConfiguredFallbackFont(
                    bodyPath,
                    "SourceHanSansHWSC-SDF-Body",
                    samplingPointSize: 60,
                    atlasPadding: 6,
                    scale: BodyFontScale.Value,
                    baselineOffset: BodyFontBaselineOffset.Value,
                    targetLineHeight: 0f);

                if (_bodyFallback != null && _bodyFallback.material != null)
                {
                    // Slight SDF weight boost from Regular (400) toward SemiBold (~550) to match Inconsolata-SemiBold
                    if (_bodyFallback.material.HasProperty("_FaceDilate"))
                        _bodyFallback.material.SetFloat("_FaceDilate", 0.06f);
                }
            }

            // Configure outline material from Mix Sassitude_CZ_SDF_outline once it is loaded in memory
            if (sassitudeOutline != null && sassitudeOutline.material != null && _displayOutlineFallback != null)
            {
                if (_displayOutlineFallback.material == null || _displayOutlineFallback.material.name != "LXGWMarkerGothic-SDF-Outline-Mat")
                {
                    Material outlineMat = new Material(sassitudeOutline.material)
                    {
                        name = "LXGWMarkerGothic-SDF-Outline-Mat"
                    };
                    outlineMat.SetTexture("_MainTex", _displayOutlineFallback.atlasTexture);
                    if (outlineMat.HasProperty("_TextureWidth")) outlineMat.SetFloat("_TextureWidth", _displayOutlineFallback.atlasWidth);
                    if (outlineMat.HasProperty("_TextureHeight")) outlineMat.SetFloat("_TextureHeight", _displayOutlineFallback.atlasHeight);
                    if (outlineMat.HasProperty("_GradientScale")) outlineMat.SetFloat("_GradientScale", _displayOutlineFallback.atlasPadding + 1f);
                    // Tuned for CJK stroke density so black outline matches Mix Sassitude while inner strokes stay crisp
                    if (outlineMat.HasProperty("_FaceDilate")) outlineMat.SetFloat("_FaceDilate", 0.42f);
                    if (outlineMat.HasProperty("_OutlineWidth")) outlineMat.SetFloat("_OutlineWidth", 0.85f);
                    _displayOutlineFallback.material = outlineMat;
                    Log.LogInfo("Configured matched SDF black outline material for LXGWMarkerGothic-SDF-Outline.");
                }
            }

            // Attach role-specific fallbacks to primary fonts while keeping original fonts primary for Latin/Digits/Symbols!
            int attachedCount = 0;
            foreach (TMP_FontAsset font in allFonts)
            {
                if (font == null) continue;
                if (font == _displayNormalFallback || font == _displayOutlineFallback || font == _bodyFallback)
                    continue;

                if (font.name == "Mix Sassitude_CZ_SDF_outline")
                {
                    AttachFallback(font, _displayOutlineFallback);
                    attachedCount++;
                }
                else if (font.name.IndexOf("Sassitude", StringComparison.OrdinalIgnoreCase) >= 0)
                {
                    AttachFallback(font, _displayNormalFallback);
                    attachedCount++;
                }
                else if (font.name.IndexOf("Inconsolata", StringComparison.OrdinalIgnoreCase) >= 0 ||
                         font.name.IndexOf("Liberation", StringComparison.OrdinalIgnoreCase) >= 0 ||
                         font.name.IndexOf("ARIAL", StringComparison.OrdinalIgnoreCase) >= 0 ||
                         font.name.IndexOf("Roboto", StringComparison.OrdinalIgnoreCase) >= 0)
                {
                    AttachFallback(font, _bodyFallback);
                    attachedCount++;
                }
            }

            // Also register in global TMP_Settings.fallbackFontAssets as final safety net (zero OS system fonts!)
            if (TMP_Settings.fallbackFontAssets != null)
            {
                if (_bodyFallback != null && !TMP_Settings.fallbackFontAssets.Contains(_bodyFallback))
                    TMP_Settings.fallbackFontAssets.Add(_bodyFallback);
                if (_displayNormalFallback != null && !TMP_Settings.fallbackFontAssets.Contains(_displayNormalFallback))
                    TMP_Settings.fallbackFontAssets.Add(_displayNormalFallback);
            }

            Log.LogInfo($"Verified Chinese fallback mounting across {attachedCount} primary TMP_FontAssets.");
        }

        private static TMP_FontAsset CreateConfiguredFallbackFont(
            string fontFilePath,
            string assetName,
            int samplingPointSize,
            int atlasPadding,
            float scale,
            float baselineOffset,
            float targetLineHeight)
        {
            TMP_FontAsset asset = TMP_FontAsset.CreateFontAsset(
                fontFilePath,
                0,
                samplingPointSize,
                atlasPadding,
                GlyphRenderMode.SDFAA,
                2048,
                2048);

            if (asset == null)
            {
                Log.LogError($"TMP_FontAsset.CreateFontAsset returned null for {fontFilePath}");
                return null;
            }

            // Keep CreateFontAsset(string fontFilePath, ...)'s native DynamicOS population mode
            // so TMP references m_SourceFontFilePath cleanly without 'Unable to load font face for []' warnings.
            asset.isMultiAtlasTexturesEnabled = true;
            asset.name = assetName;

            FaceInfo fi = asset.faceInfo;
            fi.scale = scale;
            fi.baseline = baselineOffset;
            if (targetLineHeight > 0f)
            {
                fi.lineHeight = targetLineHeight;
            }
            asset.faceInfo = fi;

            if (!string.IsNullOrEmpty(PreloadCharacters))
            {
                // Preload only non-ASCII characters into fallback so ASCII/numbers ALWAYS stay in primary font!
                string cjkChars = new string(PreloadCharacters.Where(c => c > 127).ToArray());
                bool ok = asset.TryAddCharacters(cjkChars, out string missing, false);
                Log.LogInfo($"Created {assetName}: preloaded {cjkChars.Length} non-ASCII glyphs (allFound={ok}, missingCount={(missing?.Length ?? 0)}, atlasPages={asset.atlasTextureCount}).");
            }

            return asset;
        }

        private static void AttachFallback(TMP_FontAsset primary, TMP_FontAsset fallback)
        {
            if (primary == null || fallback == null) return;
            if (primary.fallbackFontAssetTable == null)
                primary.fallbackFontAssetTable = new List<TMP_FontAsset>();
            if (!primary.fallbackFontAssetTable.Contains(fallback))
                primary.fallbackFontAssetTable.Insert(0, fallback);
        }

        [DllImport("kernel32.dll")]
        private static extern void ExitProcess(uint uExitCode);

        private void OnApplicationQuitting()
        {
            try
            {
                PlayerPrefs.Save();

                // Cleanly shut down SteamAPI if initialized so Steam Cloud & play status finalize immediately
                Type steamMgrType = AccessTools.TypeByName("SteamManager");
                PropertyInfo initProp = steamMgrType?.GetProperty("Initialized", BindingFlags.Public | BindingFlags.Static);
                if (initProp != null && initProp.GetValue(null) is bool isInit && isInit)
                {
                    Type steamApiType = AccessTools.TypeByName("Steamworks.SteamAPI");
                    MethodInfo shutdownMethod = steamApiType?.GetMethod("Shutdown", BindingFlags.Public | BindingFlags.Static);
                    shutdownMethod?.Invoke(null, null);
                }

                Log?.LogInfo("Clean shutdown finalized (bypassing Unity 6000 x86 MonoMod mono_domain_free bug).");
            }
            catch
            {
                // Ignore teardown cleanup errors
            }

            // Clean Win32 ExitProcess(0): flushes OS/CRT buffers & DLL_PROCESS_DETACH without hitting mono_domain_free crash
            ExitProcess(0);
        }

        internal static void RefreshAllActiveTextsInScene()
        {
            LocalizationManager.LocalizeAll(true);
            foreach (TMP_Text tmp in UnityEngine.Object.FindObjectsByType<TMP_Text>(FindObjectsSortMode.None))
            {
                if (tmp != null && tmp.gameObject.activeInHierarchy)
                {
                    tmp.havePropertiesChanged = true;
                    tmp.SetAllDirty();
                }
            }
        }

        internal static void RefreshSettingsToggleLabels()
        {
            SettingsManager sm = UnityEngine.Object.FindFirstObjectByType<SettingsManager>();
            if (sm == null) return;

            bool zh = IsChineseActive();
            string onTxt = zh ? GetUiOverride("settings_toggle_on", "开启") : "ON";
            string offTxt = zh ? GetUiOverride("settings_toggle_off", "关闭") : "OFF";

            SetButtonChildText(sm.TutorialOn, onTxt);
            SetButtonChildText(sm.TutorialOff, offTxt);
            SetButtonChildText(sm.MusicOn, onTxt);
            SetButtonChildText(sm.MusicOff, offTxt);
            SetButtonChildText(sm.SoundOn, onTxt);
            SetButtonChildText(sm.SoundOff, offTxt);
        }

        private static void SetButtonChildText(UnityEngine.UI.Button btn, string text)
        {
            if (btn == null) return;
            TMP_Text t = btn.GetComponentInChildren<TMP_Text>(true);
            if (t != null) t.text = text;
        }

        private void ApplyHarmonyPatches()
        {
            _harmony.PatchAll(typeof(HarmonyPatches));

            // Also patch TimerDock/<UpdateTime>d__9::MoveNext via reflection for live countdown "48s" -> "48秒"
            Type timerCoroutine = typeof(TimerDock).GetNestedTypes(BindingFlags.NonPublic | BindingFlags.Public)
                .FirstOrDefault(t => t.Name.Contains("UpdateTime"));
            MethodInfo moveNext = timerCoroutine?.GetMethod("MoveNext", BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public);
            if (moveNext != null)
            {
                FieldInfo thisField = timerCoroutine.GetFields(BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic)
                    .FirstOrDefault(f => f.FieldType == typeof(TimerDock));
                HarmonyPatches.TimerDockCoroutineThisField = thisField;
                _harmony.Patch(moveNext, postfix: new HarmonyMethod(typeof(HarmonyPatches), nameof(HarmonyPatches.TimerDock_MoveNext_Postfix)));
                Log.LogInfo("Patched TimerDock.<UpdateTime>.MoveNext for localized seconds unit.");
            }
        }

        private IEnumerator QuickQuitRoutine()
        {
            yield return new WaitForSecondsRealtime(1.5f);
            Log.LogInfo("[QuitTest] Calling Application.Quit()...");
            Application.Quit();
        }

        // Optional automated verification tour (--zhcn-autotest / --zhcn-autotest-en CLI flags only; completely dormant in normal play)
        private IEnumerator AutoVerificationRoutine(bool englishBeforeMode = false)
        {
            string outDir = Path.Combine(Paths.GameRootPath, englishBeforeMode ? "Verification_EN" : "Verification_ZhCN");
            Directory.CreateDirectory(outDir);
            var reportLines = new List<string>();

            Log.LogInfo($"[AutoTest] Starting automated multi-scene visual & glyph verification (englishBeforeMode={englishBeforeMode})...");
            if (englishBeforeMode)
                LocalizationManager.SetLanguageAndCode("English", "en", true, true);
            else
                LocalizationManager.SetLanguageAndCode("Chinese (Simplified)", "zh", true, true);
            SetupChineseFallbackFonts();
            RefreshAllActiveTextsInScene();
            RefreshSettingsToggleLabels();

            yield return new WaitForSecondsRealtime(1.5f);
            AuditSceneTexts("MainMenu", reportLines);
            ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "01_main_menu.png"));
            yield return new WaitForSecondsRealtime(0.5f);

            SettingsManager sm = UnityEngine.Object.FindFirstObjectByType<SettingsManager>();
            if (sm != null)
            {
                sm.Open();
                yield return new WaitForSecondsRealtime(0.9f);
                AuditSceneTexts("MainMenu_Settings", reportLines);
                ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "02_settings_panel.png"));
                yield return new WaitForSecondsRealtime(0.4f);
                sm.Close();
                yield return new WaitForSecondsRealtime(0.4f);
            }

            SceneManager.LoadScene("Help");
            yield return new WaitForSecondsRealtime(1.4f);
            AuditSceneTexts("Help", reportLines);
            ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "03_help_screen.png"));
            yield return new WaitForSecondsRealtime(0.5f);

            SceneManager.LoadScene("Encyclopedia");
            yield return new WaitForSecondsRealtime(1.4f);
            EncFillContent enc = UnityEngine.Object.FindFirstObjectByType<EncFillContent>();
            if (enc != null)
            {
                MethodInfo showAll = typeof(EncFillContent).GetMethod("ShowAll", BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public);
                showAll?.Invoke(enc, null);
                yield return new WaitForSecondsRealtime(0.5f);
                enc.ShowDetail(107, false); // Nuclear energy card with upgrades, costs, time ("220秒"), event chances
                yield return new WaitForSecondsRealtime(1.8f);
                AuditSceneTexts("Encyclopedia_Card_107", reportLines);
                ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "04_encyclopedia_card.png"));
                yield return new WaitForSecondsRealtime(0.4f);

                enc.ShowGeneral();
                yield return new WaitForSecondsRealtime(1.8f);
                AuditSceneTexts("Encyclopedia_General", reportLines);
                ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "05_encyclopedia_general.png"));
                yield return new WaitForSecondsRealtime(0.4f);
            }

            SceneManager.LoadScene("Cards");
            yield return new WaitForSecondsRealtime(2.0f);
            AuditSceneTexts("Cards_Tutorial", reportLines);
            ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "06_gameplay_tutorial.png"));
            yield return new WaitForSecondsRealtime(0.4f);

            // Also inspect LeftInfoPanel on Industry SectorCard & ResourceCard
            TutorialManager tm = UnityEngine.Object.FindFirstObjectByType<TutorialManager>();
            if (tm != null) tm.gameObject.SetActive(false);
            LeftInfoPanel lip = UnityEngine.Object.FindFirstObjectByType<LeftInfoPanel>();
            SectorCard sc = UnityEngine.Object.FindFirstObjectByType<SectorCard>();
            if (lip != null && sc != null)
            {
                lip.Open(sc);
                yield return new WaitForSecondsRealtime(1.0f);
                AuditSceneTexts("Cards_SectorPanel", reportLines);
                ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "07_gameplay_sector_panel.png"));
                yield return new WaitForSecondsRealtime(0.4f);
            }

            ResourceCard rc = UnityEngine.Object.FindFirstObjectByType<ResourceCard>();
            if (lip != null && rc != null)
            {
                lip.Open(rc);
                yield return new WaitForSecondsRealtime(1.0f);
                AuditSceneTexts("Cards_ResourcePanel", reportLines);
                ScreenCapture.CaptureScreenshot(Path.Combine(outDir, "08_gameplay_resource_panel.png"));
                yield return new WaitForSecondsRealtime(0.4f);
            }

            File.WriteAllLines(Path.Combine(outDir, "runtime_text_audit.log"), reportLines, Encoding.UTF8);
            Log.LogInfo($"[AutoTest] Completed! Wrote {reportLines.Count} audit entries to {outDir}\\runtime_text_audit.log");
            if (englishBeforeMode)
            {
                // Restore Chinese language preference before exit so normal play remains in Simplified Chinese
                LocalizationManager.SetLanguageAndCode("Chinese (Simplified)", "zh", true, true);
            }
            yield return new WaitForSecondsRealtime(0.5f);
            Application.Quit();
        }

        private static void AuditSceneTexts(string stageName, List<string> reportLines)
        {
            reportLines.Add($"=== STAGE: {stageName} (Lang={LocalizationManager.CurrentLanguage} [{LocalizationManager.CurrentLanguageCode}]) ===");
            int missingGlyphTotal = 0;
            foreach (TMP_Text t in UnityEngine.Object.FindObjectsByType<TMP_Text>(FindObjectsSortMode.None))
            {
                if (t == null || !t.gameObject.activeInHierarchy) continue;
                string txt = t.text ?? "";
                if (string.IsNullOrWhiteSpace(txt)) continue;

                t.ForceMeshUpdate(true, true);
                TMP_TextInfo ti = t.textInfo;
                int missingInComp = 0;
                if (ti != null && ti.characterInfo != null)
                {
                    for (int i = 0; i < ti.characterCount; i++)
                    {
                        TMP_CharacterInfo ci = ti.characterInfo[i];
                        if (ci.character <= 32 || ci.elementType != TMP_TextElementType.Character) continue;
                        if (ci.fontAsset == null || ci.textElement == null || (ci.textElement.glyphIndex == 0 && ci.character != 0))
                        {
                            missingInComp++;
                            reportLines.Add($"  [MISSING_GLYPH] char='{ci.character}' (U+{(int)ci.character:X4}) in {t.name}");
                        }
                    }
                }
                missingGlyphTotal += missingInComp;
                string flat = txt.Replace("\r", "").Replace("\n", "\\n");
                if (flat.Length > 100) flat = flat.Substring(0, 100) + "...";
                reportLines.Add($"  [{t.GetType().Name}] font={t.font?.name} missing={missingInComp} text=\"{flat}\"");
            }
            reportLines.Add($"--- Stage {stageName} total missing glyphs: {missingGlyphTotal} ---");
        }
    }

    internal class ZhCNRunner : MonoBehaviour
    {
        private void Update()
        {
            if (Input.GetKeyDown(KeyCode.F11))
            {
                string shotDir = Path.Combine(Paths.GameRootPath, "Screenshots_ZhCN");
                Directory.CreateDirectory(shotDir);
                string file = Path.Combine(shotDir, $"beecarbonize_{DateTime.Now:yyyyMMdd_HHmmss}.png");
                ScreenCapture.CaptureScreenshot(file);
                ZhCNPlugin.Log?.LogInfo($"Captured screenshot: {file}");
            }
        }
    }

    internal static class HarmonyPatches
    {
        internal static FieldInfo TimerDockCoroutineThisField;
        private static readonly FieldInfo TimerDockTextField = AccessTools.Field(typeof(TimerDock), "currentTimeText");
        private static readonly FieldInfo SectorSpeedTextField = AccessTools.Field(typeof(SectorCard), "speedText");
        private static readonly FieldInfo EncDetailEffectsTextField = AccessTools.Field(typeof(EncDetail), "EffectsText");
        private static readonly Regex EncSecondsRegex = new Regex(@"(?<=:\s+\d+)s(?=\r?\n|$)", RegexOptions.Compiled);

        [HarmonyPatch(typeof(LocalizationManager), nameof(LocalizationManager.InitializeIfNeeded))]
        [HarmonyPostfix]
        public static void LocalizationManager_InitializeIfNeeded_Postfix()
        {
            ZhCNPlugin.InjectAllSources();
        }

        [HarmonyPatch(typeof(LocalizationManager), nameof(LocalizationManager.UpdateSources))]
        [HarmonyPostfix]
        public static void LocalizationManager_UpdateSources_Postfix()
        {
            ZhCNPlugin.InjectAllSources();
        }

        // Prevent RefreshTexts / Google Live Sync from overwriting our in-memory Chinese dictionary
        [HarmonyPatch(typeof(LanguageSourceData), nameof(LanguageSourceData.Import_Google))]
        [HarmonyPrefix]
        public static bool LanguageSourceData_ImportGoogle_Prefix()
        {
            return false;
        }

        // Localize ResourceCard names ("Production", "People", "Science") dynamically across all languages
        [HarmonyPatch(typeof(CardBase), nameof(CardBase.GetName))]
        [HarmonyPostfix]
        public static void CardBase_GetName_Postfix(CardBase __instance, ref string __result)
        {
            if (__instance is ResourceCard rc && rc.Data != null)
            {
                string key = rc.Data.Type.ToString();
                string loc = LocalizationManager.GetTranslation(key);
                if (!string.IsNullOrEmpty(loc))
                    __result = loc;
            }
        }

        // Polish ResourceCard tooltip full-width period in Chinese ("当前拥有 2 <sprite=0>。")
        [HarmonyPatch(typeof(ResourceCard), nameof(ResourceCard.ToString))]
        [HarmonyPostfix]
        public static void ResourceCard_ToString_Postfix(ref string __result)
        {
            if (ZhCNPlugin.IsChineseActive() && !string.IsNullOrEmpty(__result))
            {
                __result = __result.Replace(">.\n\n", ">。\n\n");
            }
        }

        // Localize hardcoded " s" unit on SectorCard speed readout ("12 秒")
        [HarmonyPatch(typeof(SectorCard), nameof(SectorCard.Init))]
        [HarmonyPatch(typeof(SectorCard), nameof(SectorCard.AddCardToSector))]
        [HarmonyPatch(typeof(SectorCard), nameof(SectorCard.RemoveCardFromSector))]
        [HarmonyPostfix]
        public static void SectorCard_SpeedUnit_Postfix(SectorCard __instance)
        {
            if (!ZhCNPlugin.IsChineseActive() || __instance == null) return;
            if (SectorSpeedTextField?.GetValue(__instance) is TMP_Text speedText && !string.IsNullOrEmpty(speedText.text))
            {
                if (speedText.text.EndsWith(" s", StringComparison.Ordinal))
                {
                    string unit = ZhCNPlugin.GetUiOverride("unit_seconds_spaced", " 秒");
                    speedText.text = speedText.text.Substring(0, speedText.text.Length - 2) + unit;
                }
            }
        }

        // Localize hardcoded "s" unit on TimerDock ("48秒")
        public static void TimerDock_MoveNext_Postfix(object __instance)
        {
            if (!ZhCNPlugin.IsChineseActive() || __instance == null || TimerDockCoroutineThisField == null) return;
            if (TimerDockCoroutineThisField.GetValue(__instance) is TimerDock dock)
            {
                if (TimerDockTextField?.GetValue(dock) is TMP_Text txt && !string.IsNullOrEmpty(txt.text))
                {
                    if (txt.text.EndsWith("s", StringComparison.Ordinal))
                    {
                        string unit = ZhCNPlugin.GetUiOverride("unit_seconds_compact", "秒");
                        txt.text = txt.text.Substring(0, txt.text.Length - 1) + unit;
                    }
                }
            }
        }

        // Localize hardcoded "s" unit in Encyclopedia card detail ("升级耗时:  70秒")
        [HarmonyPatch(typeof(EncDetail), nameof(EncDetail.ShowCard))]
        [HarmonyPostfix]
        public static void EncDetail_ShowCard_Postfix(EncDetail __instance)
        {
            if (!ZhCNPlugin.IsChineseActive() || __instance == null) return;
            if (EncDetailEffectsTextField?.GetValue(__instance) is TMP_Text effectsTxt && !string.IsNullOrEmpty(effectsTxt.text))
            {
                string unit = ZhCNPlugin.GetUiOverride("unit_seconds_compact", "秒");
                effectsTxt.text = EncSecondsRegex.Replace(effectsTxt.text, unit);
            }
        }

        // Localize hardcoded "-card", "+card", and "game over" in EventEffectsDock::GetEffectLine
        [HarmonyPatch(typeof(EventEffectsDock), "GetEffectLine")]
        [HarmonyPostfix]
        public static void EventEffectsDock_GetEffectLine_Postfix(ref string __result)
        {
            if (!ZhCNPlugin.IsChineseActive() || string.IsNullOrEmpty(__result)) return;
            __result = __result
                .Replace("-card</color>", ZhCNPlugin.GetUiOverride("effect_remove_card", "-卡牌</color>"))
                .Replace("+card</color>", ZhCNPlugin.GetUiOverride("effect_add_card", "+卡牌</color>"))
                .Replace("game over", ZhCNPlugin.GetUiOverride("effect_game_over", "游戏结束"));
        }

        // Add native "简中" (zh) button into MainMenu Settings language selector & sync ON/OFF labels
        [HarmonyPatch(typeof(SettingsManager), "Start")]
        [HarmonyPostfix]
        public static void SettingsManager_Start_Postfix(SettingsManager __instance)
        {
            if (__instance == null || __instance.LangButtons == null || __instance.LangButtons.Length == 0)
                return;

            // In --zhcn-autotest-en before-patch screenshot mode, keep vanilla 5-language settings bar intact
            if (Environment.GetCommandLineArgs().Any(a => string.Equals(a, "--zhcn-autotest-en", StringComparison.OrdinalIgnoreCase)))
                return;

            try
            {
                if (!__instance.LangButtons.Any(b => b != null && string.Equals(b.LangCode, "zh", StringComparison.OrdinalIgnoreCase)))
                {
                    LangButton enBtn = __instance.LangButtons.FirstOrDefault(b => b != null && b.LangCode == "en") ?? __instance.LangButtons[0];
                    if (enBtn != null)
                    {
                        GameObject zhGo = UnityEngine.Object.Instantiate(enBtn.gameObject, enBtn.transform.parent);
                        zhGo.name = "Text ZH";
                        LangButton zhLangBtn = zhGo.GetComponent<LangButton>();
                        zhLangBtn.LangCode = "zh";

                        TMP_Text enLabel = enBtn.GetComponentInChildren<TMP_Text>(true);
                        TMP_Text label = zhGo.GetComponentInChildren<TMP_Text>(true);
                        if (label != null)
                        {
                            label.text = ZhCNPlugin.GetUiOverride("settings_lang_zh_label", "简中");
                            label.enableAutoSizing = false;
                            label.textWrappingMode = TextWrappingModes.NoWrap;
                            label.overflowMode = TextOverflowModes.Overflow;
                            label.alignment = TextAlignmentOptions.Center;
                            float baseSize = enLabel != null ? enLabel.fontSize : label.fontSize;
                            label.fontSize = baseSize * 0.78f;
                        }

                        UnityEngine.UI.Button uiBtn = zhLangBtn.Button;
                        if (uiBtn != null)
                        {
                            uiBtn.onClick = new UnityEngine.UI.Button.ButtonClickedEvent();
                            uiBtn.onClick.AddListener(() => __instance.SetLangFromButton(zhLangBtn));
                        }

                        // Extend black pill background slightly to the right (keeping left edge 100% aligned with Tutorial toggle below)
                        Transform langParent = enBtn.transform.parent?.parent;
                        Transform switchLine = langParent?.Find("language_switch_line (1)");
                        if (switchLine != null && switchLine.GetComponent<RectTransform>() is RectTransform lineRt)
                        {
                            lineRt.sizeDelta = new Vector2(lineRt.sizeDelta.x + 34f, lineRt.sizeDelta.y);
                            lineRt.anchoredPosition = new Vector2(lineRt.anchoredPosition.x + 17f, lineRt.anchoredPosition.y);
                        }

                        // Order buttons cleanly: [简中, EN, CZ, ES, FR, PT] with generous single-line spacing
                        var ordered = new List<LangButton> { zhLangBtn };
                        foreach (string code in new[] { "en", "cs", "es", "fr", "pt" })
                        {
                            LangButton found = __instance.LangButtons.FirstOrDefault(b => b != null && b.LangCode == code);
                            if (found != null && !ordered.Contains(found)) ordered.Add(found);
                        }
                        foreach (LangButton rem in __instance.LangButtons)
                        {
                            if (rem != null && !ordered.Contains(rem)) ordered.Add(rem);
                        }

                        float[] xPositions = { 23f, 99f, 169f, 239f, 309f, 379f };
                        for (int i = 0; i < ordered.Count; i++)
                        {
                            if (ordered[i].GetComponent<RectTransform>() is RectTransform rt)
                            {
                                float x = i < xPositions.Length ? xPositions[i] : (23f + i * 70f);
                                rt.anchoredPosition = new Vector2(x, rt.anchoredPosition.y);
                                rt.sizeDelta = new Vector2(i == 0 ? 78f : 60f, rt.sizeDelta.y);
                            }
                        }

                        __instance.LangButtons = ordered.ToArray();
                        ZhCNPlugin.Log.LogInfo("Added native '简中' (zh) button to Settings language selector.");
                    }
                }

                // Refresh active language button highlight & LangRider position
                string curCode = LocalizationManager.CurrentLanguageCode ?? "";
                foreach (LangButton lb in __instance.LangButtons)
                {
                    if (lb == null || lb.Button == null) continue;
                    bool isCur = curCode.StartsWith(lb.LangCode, StringComparison.OrdinalIgnoreCase);
                    lb.Button.interactable = !isCur;
                    if (isCur && __instance.LangRider != null)
                    {
                        Canvas.ForceUpdateCanvases();
                        __instance.LangRider.transform.position = lb.transform.position;
                    }
                }

                ZhCNPlugin.RefreshSettingsToggleLabels();
            }
            catch (Exception ex)
            {
                ZhCNPlugin.Log.LogError($"SettingsManager_Start_Postfix error: {ex}");
            }
        }

        [HarmonyPatch(typeof(SettingsManager), nameof(SettingsManager.SetLangFromButton))]
        [HarmonyPostfix]
        public static void SettingsManager_SetLangFromButton_Postfix()
        {
            ZhCNPlugin.RefreshSettingsToggleLabels();
            ZhCNPlugin.RefreshAllActiveTextsInScene();
        }
    }
}
