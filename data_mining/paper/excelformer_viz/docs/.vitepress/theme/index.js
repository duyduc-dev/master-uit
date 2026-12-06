import DefaultTheme from 'vitepress/theme'
import './custom.css'
import GluAge from '../components/GluAge.vue'
import GluSteps from '../components/GluSteps.vue'
import MixupConflict from '../components/MixupConflict.vue'
import HidMixSteps from '../components/HidMixSteps.vue'
import FeatMixSteps from '../components/FeatMixSteps.vue'
import HeadSteps from '../components/HeadSteps.vue'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('GluAge', GluAge)
    app.component('GluSteps', GluSteps)
    app.component('MixupConflict', MixupConflict)
    app.component('HidMixSteps', HidMixSteps)
    app.component('FeatMixSteps', FeatMixSteps)
    app.component('HeadSteps', HeadSteps)
  }
}
