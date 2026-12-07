export const f2 = (x) => (Math.round(x * 100) / 100).toFixed(2)
// diverging cell colour: blue for positive, orange for negative, stronger with |v|/scale
export const heat = (v, scale = 1.5) => `rgba(${v >= 0 ? '47,111,237' : '214,90,60'},${0.12 + 0.55 * Math.min(1, Math.abs(v) / scale)})`
