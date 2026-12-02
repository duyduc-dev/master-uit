// phosphor-react-native's own source passes `className` to <Svg>; react-native-svg's types lack it.
import 'react-native-svg';

declare module 'react-native-svg' {
  interface SvgProps {
    className?: string;
  }
}
