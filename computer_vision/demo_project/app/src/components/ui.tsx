// The small building blocks of the page, after the shadcn components of the web frontend
// (square corners, thin borders, JetBrains Mono).
import { type PropsWithChildren, type ReactNode } from 'react';
import { Pressable, StyleSheet, Text, View, type StyleProp, type TextProps, type ViewStyle } from 'react-native';
import type { Icon } from 'phosphor-react-native';
import { useTheme } from '../theme/theme';

const FONTS = {
  regular: 'JetBrainsMono_400Regular',
  medium: 'JetBrainsMono_500Medium',
  semibold: 'JetBrainsMono_600SemiBold',
};

export function AppText({
  size = 14,
  weight = 'regular',
  muted = false,
  color,
  style,
  ...props
}: TextProps & { size?: number; weight?: keyof typeof FONTS; muted?: boolean; color?: string }) {
  const { colors } = useTheme();
  return (
    <Text
      style={[
        {
          fontFamily: FONTS[weight],
          fontSize: size,
          lineHeight: Math.round(size * 1.45),
          color: color ?? (muted ? colors.mutedForeground : colors.foreground),
        },
        style,
      ]}
      {...props}
    />
  );
}

/** A titled block of the page: icon and name on the left, an optional note on the right. */
export function Section({
  icon: TitleIcon,
  title,
  aside,
  children,
}: PropsWithChildren<{ icon: Icon; title: string; aside?: ReactNode }>) {
  const { colors } = useTheme();
  return (
    <View style={styles.section}>
      <View style={styles.sectionHeader}>
        <View style={styles.sectionTitle}>
          <TitleIcon size={20} color={colors.foreground} />
          <AppText accessibilityRole="header" style={styles.shrink}>
            {title}
          </AppText>
        </View>
        {aside}
      </View>
      {children}
    </View>
  );
}

export function Badge({ children }: PropsWithChildren) {
  const { colors } = useTheme();
  return <View style={[styles.badge, { borderColor: colors.border }]}>{children}</View>;
}

export function Card({ children, style }: PropsWithChildren<{ style?: StyleProp<ViewStyle> }>) {
  const { colors } = useTheme();
  return <View style={[styles.card, { backgroundColor: colors.card, borderColor: colors.cardRing }, style]}>{children}</View>;
}

/** A full width button with an icon, like the outline button of the web frontend. */
export function ActionButton({
  icon: ButtonIcon,
  label,
  disabled,
  onPress,
}: {
  icon: Icon;
  label: string;
  disabled: boolean;
  onPress: () => void;
}) {
  const { colors } = useTheme();
  return (
    <Pressable
      accessibilityRole="button"
      disabled={disabled}
      onPress={onPress}
      style={({ pressed }) => [
        styles.actionButton,
        { borderColor: colors.border, backgroundColor: pressed ? colors.accent : colors.buttonBackground },
        disabled && styles.disabled,
      ]}
    >
      <ButtonIcon size={16} color={colors.foreground} />
      <AppText size={12} weight="medium">
        {label}
      </AppText>
    </Pressable>
  );
}

/** A probability (0 to 1) as a bar; the highlighted one uses the strong color. */
export function ScoreBar({ label, score, highlight }: { label: string; score: number; highlight: boolean }) {
  const { colors } = useTheme();
  const percent = Math.min(100, Math.max(0, score * 100));
  return (
    <View
      accessible
      accessibilityRole="progressbar"
      accessibilityLabel={label}
      accessibilityValue={{ min: 0, max: 100, now: Math.round(percent) }}
      style={[styles.track, { backgroundColor: colors.muted }]}
    >
      <View
        style={{
          height: '100%',
          width: `${percent}%`,
          backgroundColor: highlight ? colors.foreground : colors.mutedForeground,
        }}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  section: { gap: 16 },
  sectionHeader: { flexDirection: 'row', flexWrap: 'wrap', alignItems: 'center', justifyContent: 'space-between', gap: 8 },
  sectionTitle: { flexDirection: 'row', alignItems: 'center', gap: 8, flexShrink: 1 },
  shrink: { flexShrink: 1 },
  badge: { flexDirection: 'row', alignItems: 'center', gap: 4, minHeight: 20, paddingHorizontal: 8, borderWidth: 1 },
  card: { borderWidth: 1, overflow: 'hidden' },
  track: { height: 6, overflow: 'hidden' },
  actionButton: { height: 44, flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 8, borderWidth: 1 },
  disabled: { opacity: 0.5 },
});
