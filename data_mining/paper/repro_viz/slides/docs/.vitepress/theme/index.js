import SlideLayout from '../components/SlideLayout.vue'
import Deck from '../components/Deck.vue'
import Slide from '../components/Slide.vue'
import GluPlot from '../components/GluPlot.vue'
import GluToken from '../components/GluToken.vue'
import HeadFlow from '../components/HeadFlow.vue'
import HidMix from '../components/HidMix.vue'
import FeatMix from '../components/FeatMix.vue'
import './slides.css'

export default {
  Layout: SlideLayout,
  enhanceApp({ app }) {
    for (const [n, c] of Object.entries({ Deck, Slide, GluPlot, GluToken, HeadFlow, HidMix, FeatMix })) app.component(n, c)
  }
}
