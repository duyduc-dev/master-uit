import { TimerIcon } from 'phosphor-react-native/src/icons/Timer';
import { StyleSheet, View } from 'react-native';
import { ICONS, NAMES } from '../labels';
import { THRESHOLD } from '../model/classifier';
import { useTheme } from '../theme/theme';
import type { Label, Prediction } from '../types';
import { AppText, Badge, Card, ScoreBar } from './ui';

/** The answer and the score of each group. */
export function PredictionCard({ result }: { result: Prediction }) {
  const { colors } = useTheme();
  const scores = Object.entries(result.scores) as [Label, number][];
  // the strongest bar is the best score, also when the answer is "not sure"
  const [best] = scores.reduce((top, entry) => (entry[1] > top[1] ? entry : top));
  const LabelIcon = ICONS[result.label];

  return (
    <Card>
      <View style={[styles.header, { borderColor: colors.border }]}>
        <LabelIcon size={32} color={colors.foreground} />
        <View style={styles.title}>
          <AppText size={20} weight="semibold">
            {NAMES[result.label]}
          </AppText>
          <AppText size={12} muted>
            {result.label === 'not sure'
              ? `Không nhóm nào đạt ngưỡng ${THRESHOLD * 100}%`
              : `Xác suất ${(result.scores[result.label] * 100).toFixed(1)}%`}
          </AppText>
        </View>
        <View style={styles.time}>
          <Badge>
            <TimerIcon size={12} color={colors.foreground} />
            <AppText size={12} weight="medium" accessibilityLabel={`Thời gian dự đoán ${result.milliseconds} mili giây`}>
              {result.milliseconds} ms
            </AppText>
          </Badge>
        </View>
      </View>
      <View style={styles.scores}>
        {scores.map(([name, score]) => (
          <View key={name} style={styles.row}>
            <AppText size={12} muted={name !== best} style={styles.name}>
              {NAMES[name]}
            </AppText>
            <View style={styles.bar}>
              <ScoreBar label={NAMES[name]} score={score} highlight={name === best} />
            </View>
            <AppText size={12} muted={name !== best} style={styles.percent}>
              {(score * 100).toFixed(1)}%
            </AppText>
          </View>
        ))}
      </View>
    </Card>
  );
}

/** The best classes of the model, best first. */
export function TopClasses({ top }: { top: Prediction['top'] }) {
  const { colors } = useTheme();
  return (
    <Card>
      {top.map(({ index, name, score }, rank) => (
        <View key={index} style={[styles.topRow, rank > 0 && { borderTopWidth: 1, borderColor: colors.border }]}>
          <AppText size={12} muted style={styles.rank}>
            {rank + 1}
          </AppText>
          <AppText size={12} style={styles.className}>
            {name}
          </AppText>
          <View style={styles.topBar}>
            <ScoreBar label={name} score={score} highlight={rank === 0} />
          </View>
          <AppText size={12} style={styles.percent}>
            {(score * 100).toFixed(2)}%
          </AppText>
        </View>
      ))}
    </Card>
  );
}

const styles = StyleSheet.create({
  header: { flexDirection: 'row', alignItems: 'center', gap: 12, padding: 16, borderBottomWidth: 1 },
  title: { flex: 1, gap: 2 },
  time: { alignSelf: 'flex-start' },
  scores: { padding: 16, gap: 12 },
  row: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  name: { width: 100 },
  bar: { flex: 1 },
  percent: { width: 52, textAlign: 'right', fontVariant: ['tabular-nums'] },
  topRow: { flexDirection: 'row', alignItems: 'center', gap: 12, paddingHorizontal: 16, paddingVertical: 8 },
  rank: { width: 20 },
  className: { flex: 3 },
  topBar: { flex: 2 },
});
