import { ArticleIcon } from 'phosphor-react-native/src/icons/Article';
import { GithubLogoIcon } from 'phosphor-react-native/src/icons/GithubLogo';
import { MoonIcon } from 'phosphor-react-native/src/icons/Moon';
import { SunIcon } from 'phosphor-react-native/src/icons/Sun';
import { Linking, Pressable, StyleSheet, View } from 'react-native';
import Svg, { Circle, Path } from 'react-native-svg';
import { useTheme } from '../theme/theme';
import { AppText } from './ui';

// these two open the browser, so they are the only part of the app that needs the network
const LINKS = [
  { label: 'Bài báo', href: 'https://arxiv.org/abs/2307.09283', Icon: ArticleIcon },
  { label: 'GitHub', href: 'https://github.com/THU-MIG/RepViT', Icon: GithubLogoIcon },
];

/** ../../../frontend/public/favicon.svg */
function Logo() {
  return (
    <Svg width={24} height={24} viewBox="0 0 32 32">
      <Path d="M16 1.5 28.6 8.75v14.5L16 30.5 3.4 23.25V8.75z" fill="#5b45c9" />
      <Path d="M10 13v-3h3M19 10h3v3M22 19v3h-3M13 22h-3v-3" fill="none" stroke="#fff" strokeWidth={2} />
      <Circle cx={16} cy={16} r={2.5} fill="#fff" />
    </Svg>
  );
}

export function SiteHeader() {
  const { colors, isDark, toggleTheme } = useTheme();
  const ThemeIcon = isDark ? MoonIcon : SunIcon;

  return (
    <View style={styles.header}>
      <View style={styles.brand}>
        <Logo />
        <AppText size={12} weight="semibold">
          RepViT Studio
        </AppText>
      </View>
      <View style={styles.actions}>
        {LINKS.map(({ label, href, Icon }) => (
          <Pressable
            key={href}
            accessibilityRole="link"
            accessibilityLabel={`${label} (mở trong trình duyệt)`}
            onPress={() => Linking.openURL(href)}
            style={({ pressed }) => [styles.button, pressed && { backgroundColor: colors.accent }]}
          >
            <Icon size={16} color={colors.mutedForeground} />
          </Pressable>
        ))}
        <Pressable
          accessibilityRole="button"
          accessibilityLabel="Đổi giao diện sáng, tối"
          onPress={toggleTheme}
          style={({ pressed }) => [styles.button, pressed && { backgroundColor: colors.accent }]}
        >
          <ThemeIcon size={16} color={colors.foreground} />
        </Pressable>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  header: { height: 64, flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', paddingHorizontal: 16 },
  brand: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  actions: { flexDirection: 'row', alignItems: 'center' },
  button: { width: 36, height: 36, alignItems: 'center', justifyContent: 'center' },
});
