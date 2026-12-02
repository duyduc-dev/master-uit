import { UploadSimpleIcon } from 'phosphor-react-native/src/icons/UploadSimple';
import { Image, Pressable, StyleSheet, View } from 'react-native';
import { useTheme } from '../theme/theme';
import { AppText } from './ui';

/** Tap to choose an image from the phone. Shows the chosen one. */
export function ImageBox({
  preview,
  fileName,
  disabled,
  onPress,
}: {
  preview: string | null;
  fileName: string;
  disabled: boolean;
  onPress: () => void;
}) {
  const { colors } = useTheme();

  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={preview ? 'Chọn ảnh khác' : 'Chọn ảnh'}
      disabled={disabled}
      onPress={onPress}
      style={({ pressed }) => [
        styles.box,
        { borderColor: colors.border, backgroundColor: pressed ? colors.accent : 'transparent' },
        disabled && styles.disabled,
      ]}
    >
      {preview ? (
        <>
          <View style={styles.previewFrame}>
            <Image source={{ uri: preview }} resizeMode="contain" accessibilityLabel="Ảnh đã chọn" style={styles.preview} />
          </View>
          <View style={[styles.footer, { borderColor: colors.border }]}>
            <AppText size={12} muted numberOfLines={1} style={styles.fileName}>
              {fileName}
            </AppText>
            <View style={[styles.button, { borderColor: colors.border, backgroundColor: colors.buttonBackground }]}>
              <UploadSimpleIcon size={14} color={colors.foreground} />
              <AppText size={12} weight="medium">
                Chọn ảnh khác
              </AppText>
            </View>
          </View>
        </>
      ) : (
        <View style={styles.empty}>
          <UploadSimpleIcon size={28} color={colors.mutedForeground} />
          <AppText style={styles.center}>Chạm để chọn ảnh</AppText>
          <AppText size={12} muted style={styles.center}>
            Ảnh được xử lý ngay trên máy
          </AppText>
        </View>
      )}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  box: { borderWidth: 1, borderStyle: 'dashed' },
  disabled: { opacity: 0.5 },
  empty: { alignItems: 'center', gap: 8, paddingHorizontal: 16, paddingVertical: 48 },
  center: { textAlign: 'center' },
  previewFrame: { padding: 12 },
  preview: { width: '100%', height: 260 },
  footer: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    gap: 12,
    paddingHorizontal: 12,
    paddingVertical: 8,
    borderTopWidth: 1,
    borderStyle: 'dashed',
  },
  fileName: { flex: 1 },
  button: { height: 28, flexDirection: 'row', alignItems: 'center', gap: 4, paddingHorizontal: 10, borderWidth: 1 },
});
