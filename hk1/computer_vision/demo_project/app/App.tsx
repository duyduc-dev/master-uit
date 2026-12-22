// The page of ../frontend/src/App.tsx as a phone app. The model runs on the phone: no backend,
// no network.
import { JetBrainsMono_400Regular } from '@expo-google-fonts/jetbrains-mono/400Regular';
import { JetBrainsMono_500Medium } from '@expo-google-fonts/jetbrains-mono/500Medium';
import { JetBrainsMono_600SemiBold } from '@expo-google-fonts/jetbrains-mono/600SemiBold';
import { useFonts } from 'expo-font';
import * as ImagePicker from 'expo-image-picker';
import { StatusBar } from 'expo-status-bar';
import { CameraIcon } from 'phosphor-react-native/src/icons/Camera';
import { ChartBarIcon } from 'phosphor-react-native/src/icons/ChartBar';
import { ImageIcon } from 'phosphor-react-native/src/icons/Image';
import { ImageSquareIcon } from 'phosphor-react-native/src/icons/ImageSquare';
import { ListNumbersIcon } from 'phosphor-react-native/src/icons/ListNumbers';
import { StepsIcon } from 'phosphor-react-native/src/icons/Steps';
import { WarningCircleIcon } from 'phosphor-react-native/src/icons/WarningCircle';
import { useEffect, useRef, useState } from 'react';
import { ActivityIndicator, ScrollView, StyleSheet, View } from 'react-native';
import type { TfliteModel } from 'react-native-fast-tflite';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { ImageBox } from './src/components/image-box';
import { PredictionCard, TopClasses } from './src/components/results';
import { SiteHeader } from './src/components/site-header';
import { Steps } from './src/components/steps';
import { ActionButton, AppText, Badge, Section } from './src/components/ui';
import { classify, loadClassifier, MODEL_NAME } from './src/model/classifier';
import { explain } from './src/model/explain';
import { ThemeProvider, useTheme } from './src/theme/theme';
import type { Explanation, Prediction } from './src/types';

const message = (problem: unknown) => (problem instanceof Error ? problem.message : String(problem));

function Page() {
  const { colors, isDark } = useTheme();
  const [model, setModel] = useState<TfliteModel | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [fileName, setFileName] = useState('');
  const [result, setResult] = useState<Prediction | null>(null);
  const [error, setError] = useState('');
  const [steps, setSteps] = useState<Explanation | null>(null);
  const [stepsNote, setStepsNote] = useState('');
  const [loading, setLoading] = useState(false);
  const latest = useRef(0); // ignore the answer of an older image

  useEffect(() => {
    loadClassifier()
      .then(setModel)
      .catch((problem) => setError(`Không nạp được mô hình: ${message(problem)}`));
  }, []);

  async function openCamera() {
    const permission = await ImagePicker.requestCameraPermissionsAsync();
    if (!permission.granted) throw new Error('Chưa được phép dùng camera. Hãy bật trong Cài đặt của điện thoại.');
    try {
      return await ImagePicker.launchCameraAsync({ mediaTypes: ['images'], quality: 1 });
    } catch (problem) {
      throw new Error(`Không mở được camera: ${message(problem)}`);
    }
  }

  async function chooseImage(source: 'library' | 'camera') {
    if (!model) return;
    let request = latest.current;
    try {
      const picked =
        source === 'camera'
          ? await openCamera()
          : await ImagePicker.launchImageLibraryAsync({ mediaTypes: ['images'], quality: 1 });
      if (picked.canceled) return;
      const asset = picked.assets[0];
      request = ++latest.current;
      setPreview(asset.uri);
      setFileName(asset.fileName ?? asset.uri.split('/').pop() ?? 'ảnh');
      setResult(null);
      setSteps(null);
      setStepsNote('');
      setError('');
      setLoading(true);
      const prediction = await classify(model, asset.uri);
      if (request !== latest.current) return;
      setResult(prediction);
      setStepsNote('Đang tính từng bước…');
      // after the result is on the screen; if this fails, the result still stands
      setTimeout(() => {
        explain(asset.uri)
          .then((explanation) => {
            if (request !== latest.current) return;
            setSteps(explanation);
            setStepsNote('');
          })
          .catch((problem) => {
            if (request === latest.current) setStepsNote(`Không tính được các bước: ${message(problem)}`);
          });
      }, 100);
    } catch (problem) {
      if (request === latest.current) setError(message(problem));
    } finally {
      if (request === latest.current) setLoading(false);
    }
  }

  return (
    <SafeAreaView style={[styles.screen, { backgroundColor: colors.background }]}>
      <StatusBar style={isDark ? 'light' : 'dark'} />
      <SiteHeader />
      <ScrollView contentContainerStyle={styles.main}>
        <View style={styles.heading}>
          <AppText size={20} weight="semibold" accessibilityRole="header">
            Nhận dạng chó, mèo, chim
          </AppText>
          <AppText size={12} muted>
            {model ? MODEL_NAME : error && !preview ? 'Mô hình chưa sẵn sàng' : 'Đang nạp mô hình…'}
          </AppText>
        </View>

        <Section
          icon={ImageIcon}
          title="Ảnh đầu vào"
          aside={
            model && (
              <Badge>
                <View style={[styles.dot, { backgroundColor: colors.online }]} />
                <AppText size={12} weight="medium">
                  chạy trên máy
                </AppText>
              </Badge>
            )
          }
        >
          <ImageBox preview={preview} fileName={fileName} disabled={!model || loading} onPress={() => chooseImage('library')} />
          <ActionButton
            icon={CameraIcon}
            label="Chụp ảnh"
            disabled={!model || loading}
            onPress={() => chooseImage('camera')}
          />
        </Section>

        {(steps !== null || stepsNote !== '') && (
          <Section icon={StepsIcon} title="Từng bước xử lý">
            {steps ? <Steps steps={steps} /> : <AppText size={12} muted>{stepsNote}</AppText>}
          </Section>
        )}

        <Section icon={ChartBarIcon} title="Kết quả">
          {error ? (
            <View accessibilityRole="alert" style={[styles.alert, { borderColor: colors.border, backgroundColor: colors.card }]}>
              <WarningCircleIcon size={16} color={colors.destructive} />
              <View style={styles.alertText}>
                <AppText size={12} weight="medium" color={colors.destructive}>
                  Có lỗi
                </AppText>
                <AppText size={12} color={colors.destructive}>
                  {error}
                </AppText>
              </View>
            </View>
          ) : result ? (
            <PredictionCard result={result} />
          ) : (
            <View accessibilityLiveRegion="polite" style={[styles.placeholder, { borderColor: colors.border }]}>
              {loading ? (
                <>
                  <ActivityIndicator color={colors.mutedForeground} />
                  <AppText muted>Đang dự đoán…</AppText>
                </>
              ) : (
                <>
                  <ImageSquareIcon size={28} color={colors.mutedForeground} />
                  <AppText muted>Chưa có kết quả</AppText>
                  <AppText size={12} muted style={styles.center}>
                    Chọn một ảnh để mô hình dự đoán.
                  </AppText>
                </>
              )}
            </View>
          )}
        </Section>

        {result && (
          <Section icon={ListNumbersIcon} title={`Top ${result.top.length} trong 1.000 lớp ImageNet`}>
            <TopClasses top={result.top} />
          </Section>
        )}
      </ScrollView>
    </SafeAreaView>
  );
}

export default function App() {
  const [fontsLoaded, fontError] = useFonts({
    JetBrainsMono_400Regular,
    JetBrainsMono_500Medium,
    JetBrainsMono_600SemiBold,
  });
  if (!fontsLoaded && !fontError) return null;

  return (
    <SafeAreaProvider>
      <ThemeProvider>
        <Page />
      </ThemeProvider>
    </SafeAreaProvider>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1 },
  main: { width: '100%', maxWidth: 720, alignSelf: 'center', paddingHorizontal: 16, paddingTop: 8, paddingBottom: 48, gap: 32 },
  heading: { gap: 8 },
  dot: { width: 6, height: 6, borderRadius: 3 },
  alert: { flexDirection: 'row', gap: 8, paddingHorizontal: 10, paddingVertical: 8, borderWidth: 1 },
  alertText: { flex: 1, gap: 2 },
  placeholder: { alignItems: 'center', gap: 8, paddingHorizontal: 16, paddingVertical: 40, borderWidth: 1, borderStyle: 'dashed' },
  center: { textAlign: 'center' },
});
