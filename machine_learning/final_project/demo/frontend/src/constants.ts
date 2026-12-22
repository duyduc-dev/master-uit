import type { Attribute } from './types.ts'

export const ATTRS: [Attribute, string][] = [
  ['gender', 'Giới tính'],
  ['race', 'Chủng tộc'],
  ['age', 'Nhóm tuổi'],
]

export const attrName = (a: Attribute): string => ATTRS.find(([v]) => v === a)?.[1] ?? a
