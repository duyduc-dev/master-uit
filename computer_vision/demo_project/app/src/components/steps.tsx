import { useState } from 'react';
import { Image, Pressable, StyleSheet, View } from 'react-native';
import { NAMES } from '../labels';
import { THRESHOLD } from '../model/classifier';
import { colour } from '../model/heatmap';
import { useTheme } from '../theme/theme';
import type { Explanation } from '../types';
import { AppText, Card, ScoreBar } from './ui';

const STEPS = ['Tiền xử lý', 'Trích đặc trưng', 'Phân loại', 'Quyết định'];
const percent = (value: number, digits = 1) => `${(value * 100).toFixed(digits)}%`;

/** The four steps of one prediction, one at a time (see ../../../frontend/src/components/step-explorer.tsx). */
export function Steps({ steps }: { steps: Explanation }) {
  const [step, setStep] = useState(0);
  const Content = [Preprocessing, Features, Classification, Decision][step];

  return (
    <View style={styles.gap}>
      <View accessibilityRole="tablist" style={styles.tabs}>
        {STEPS.map((title, index) => (
          <Tab key={title} label={`${index + 1}. ${title}`} active={index === step} onPress={() => setStep(index)} />
        ))}
      </View>
      <Card style={styles.card}>
        <Content steps={steps} />
      </Card>
      <View style={styles.tabs}>
        <Tab label="← Bước trước" disabled={step === 0} onPress={() => setStep(step - 1)} />
        <Tab label="Bước tiếp →" disabled={step === STEPS.length - 1} onPress={() => setStep(step + 1)} />
      </View>
    </View>
  );
}

function Tab({ label, active, disabled, onPress }: { label: string; active?: boolean; disabled?: boolean; onPress: () => void }) {
  const { colors } = useTheme();
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityState={{ selected: active, disabled }}
      disabled={disabled}
      onPress={onPress}
      style={[
        styles.tab,
        { borderColor: colors.border, backgroundColor: active ? colors.foreground : colors.buttonBackground },
        disabled && styles.disabled,
      ]}
    >
      <AppText size={12} weight="medium" color={active ? colors.background : colors.foreground}>
        {label}
      </AppText>
    </Pressable>
  );
}

/** The items in lines of `length`. Fixed lines: percentage widths with wrapping were drawn flat. */
function rows<T>(items: T[], length: number): T[][] {
  return Array.from({ length: Math.ceil(items.length / length) }, (_, i) => items.slice(i * length, (i + 1) * length));
}

function Preprocessing({ steps }: { steps: Explanation }) {
  const { images, channels, pixel } = steps.preprocessing;
  return (
    <>
      <AppText size={13}>Đưa ảnh về đúng kích thước và thang giá trị mà mô hình đã học.</AppText>
      <View style={styles.row}>
        {images.map(({ title, size, uri }) => (
          <View key={title} style={styles.figure}>
            <Image source={{ uri }} resizeMode="contain" style={styles.square} accessibilityLabel={title} />
            <AppText size={10} style={styles.center}>
              {title}
            </AppText>
            <AppText size={10} muted>
              {size[0]}×{size[1]}
            </AppText>
          </View>
        ))}
      </View>
      <AppText size={13}>Chuẩn hóa từng kênh màu: (giá trị / 255 − trung bình) / độ lệch chuẩn</AppText>
      <View style={styles.row}>
        {channels.map(({ name, uri }) => (
          <View key={name} style={styles.figure}>
            <Image source={{ uri }} style={styles.square} accessibilityLabel={`Kênh ${name}`} />
            <AppText size={10}>Kênh {name}</AppText>
          </View>
        ))}
      </View>
      {pixel.map(({ name, value, mean, std, result }) => (
        <AppText key={name} size={11} muted>
          {name}, điểm giữa: ({value}/255 − {mean}) / {std} = {result.toFixed(3)}
        </AppText>
      ))}
      <AppText size={11} muted>
        Đầu ra: tensor 3×224×224. Màu: tím là thấp, vàng là cao.
      </AppText>
    </>
  );
}

function Features({ steps }: { steps: Explanation }) {
  return (
    <>
      <AppText size={13}>Càng sâu, bản đồ càng nhỏ còn số kênh càng nhiều.</AppText>
      {steps.features.map(({ name, blocks, shape: [channels, height, width], maps }) => (
        <View key={name} style={styles.stage}>
          <AppText size={12} weight="semibold">
            {name} · {channels} kênh {height}×{width}
          </AppText>
          <AppText size={10} muted>
            {blocks}
          </AppText>
          {rows(maps, 4).map((row, r) => (
            <View key={r} style={styles.maps}>
              {row.map((uri, channel) => (
                <View key={channel} style={styles.grow}>
                  <Image source={{ uri }} style={styles.square} accessibilityLabel={`${name}, kênh ${r * 4 + channel}`} />
                </View>
              ))}
            </View>
          ))}
        </View>
      ))}
      <AppText size={11} muted>
        Đầu ra thật của mô hình cho ảnh này. Mỗi tầng hiện 8 kênh đầu tiên (không chọn tay); mỗi hình tự co giãn màu.
      </AppText>
    </>
  );
}

function Classification({ steps }: { steps: Explanation }) {
  const { colors } = useTheme();
  const { pooled, top } = steps.classification;
  const low = Math.min(...pooled);
  const range = Math.max(...pooled) - low || 1;
  return (
    <>
      <AppText size={13}>Gộp trung bình toàn cục: mỗi bản đồ 7×7 còn một số, được {pooled.length} số.</AppText>
      <View accessible accessibilityLabel={`${pooled.length} đặc trưng`}>
        {rows(pooled, 24).map((row, r) => (
          <View key={r} style={styles.cells}>
            {row.map((value, i) => (
              <View key={i} style={[styles.cell, { backgroundColor: `rgb(${colour((value - low) / range).join(',')})` }]} />
            ))}
          </View>
        ))}
      </View>
      <AppText size={13}>
        Lớp tuyến tính đổi {pooled.length} số thành 1.000 điểm (logit), softmax đổi điểm thành xác suất. 5 lớp cao nhất:
      </AppText>
      {top.map(({ index, name, logit, score }, rank) => (
        <View key={index} style={[styles.entry, { borderColor: colors.border }]}>
          <View style={styles.line}>
            <AppText size={11} style={styles.grow}>
              {index} {name}
            </AppText>
            <AppText size={11}>{percent(score, 2)}</AppText>
          </View>
          <ScoreBar label={name} score={score} highlight={rank === 0} />
          <AppText size={10} muted>
            logit {logit.toFixed(2)}
          </AppText>
        </View>
      ))}
    </>
  );
}

function Decision({ steps }: { steps: Explanation }) {
  const { colors } = useTheme();
  const { groups, other, label } = steps.decision;
  const best = groups[0];
  return (
    <>
      <AppText size={13}>Cộng xác suất các lớp ImageNet cùng nhóm, chọn nhóm cao nhất rồi so với ngưỡng.</AppText>
      {groups.map(({ name, classes, score, parts }, rank) => (
        <View key={name} style={styles.entry}>
          <View style={styles.line}>
            <AppText size={12} muted={rank > 0} style={styles.grow}>
              {NAMES[name]} ({classes} lớp)
            </AppText>
            <AppText size={12} muted={rank > 0}>
              {percent(score)}
            </AppText>
          </View>
          <View>
            <ScoreBar label={NAMES[name]} score={score} highlight={rank === 0} />
            {/* the threshold */}
            <View style={[styles.threshold, { left: `${THRESHOLD * 100}%`, backgroundColor: colors.destructive }]} />
          </View>
          {rank === 0 && (
            <AppText size={10} muted>
              {parts.map((part) => `${part.name} ${percent(part.score)}`).join(' + ')}
              {classes > parts.length ? ` + ${classes - parts.length} lớp khác` : ''} = {percent(score)}
            </AppText>
          )}
        </View>
      ))}
      <AppText size={12} muted>
        Khác (các lớp còn lại): {percent(other)}
      </AppText>
      <View style={[styles.answer, { borderColor: colors.border }]}>
        <AppText size={13}>
          Cao nhất: {NAMES[best.name]} {percent(best.score)} {best.score >= THRESHOLD ? '≥' : '<'} ngưỡng {THRESHOLD * 100}% →{' '}
          <AppText size={13} weight="semibold">
            {NAMES[label]}
          </AppText>
        </AppText>
      </View>
      <AppText size={11} muted>
        Vạch đỏ là ngưỡng {THRESHOLD * 100}%.
      </AppText>
    </>
  );
}

const styles = StyleSheet.create({
  gap: { gap: 12 },
  tabs: { flexDirection: 'row', flexWrap: 'wrap', gap: 4 },
  tab: { flexGrow: 1, flexBasis: '45%', height: 40, alignItems: 'center', justifyContent: 'center', borderWidth: 1 },
  disabled: { opacity: 0.4 },
  card: { padding: 12, gap: 12 },
  row: { flexDirection: 'row', alignItems: 'flex-end', gap: 8 },
  figure: { flex: 1, alignItems: 'center', gap: 2 },
  square: { width: '100%', aspectRatio: 1 },
  center: { textAlign: 'center' },
  stage: { gap: 2 },
  maps: { flexDirection: 'row', gap: 4, marginTop: 2 },
  cells: { flexDirection: 'row', gap: 1, marginBottom: 1 },
  cell: { flex: 1, height: 12 },
  entry: { gap: 4 },
  line: { flexDirection: 'row', gap: 8 },
  grow: { flex: 1 },
  threshold: { position: 'absolute', top: -4, bottom: -4, width: 2 },
  answer: { borderWidth: 1, borderStyle: 'dashed', padding: 10 },
});
