import { defineConfig } from 'vitepress'

export default defineConfig({
  title: 'ExcelFormer – 3 điểm chính',
  description: 'Trực quan hoá GLU, Data Augmentation (Hid-Mix / Feat-Mix) và Prediction Head theo paper arXiv:2301.02819v4',
  lang: 'vi-VN',
  base: '/',
  markdown: { math: true },
  vue: {
    template: {
      compilerOptions: { isCustomElement: (tag) => tag.startsWith('mjx-') }
    }
  },
  themeConfig: {
    nav: [
      { text: 'GLU (P3)', link: '/glu' },
      { text: 'Data Augmentation (P2)', link: '/augmentation' },
      { text: 'Prediction Head', link: '/head' }
    ],
    sidebar: [
      { text: 'Tổng quan', link: '/' },
      { text: '§3.2 GLU (P3)', link: '/glu' },
      { text: '§4 Data Augmentation (P2)', link: '/augmentation' },
      { text: '§3.3 Prediction Head', link: '/head' }
    ],
    outline: [2, 3],
    footer: { message: 'Chen et al., ExcelFormer, KDD ’24 · arXiv:2301.02819v4' }
  }
})
