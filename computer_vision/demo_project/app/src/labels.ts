// Same names and icons as ../../frontend/src/lib/labels.ts
import type { Icon } from 'phosphor-react-native';
import { BirdIcon } from 'phosphor-react-native/src/icons/Bird';
import { CarIcon } from 'phosphor-react-native/src/icons/Car';
import { CatIcon } from 'phosphor-react-native/src/icons/Cat';
import { DogIcon } from 'phosphor-react-native/src/icons/Dog';
import { EggIcon } from 'phosphor-react-native/src/icons/Egg';
import { FishIcon } from 'phosphor-react-native/src/icons/Fish';
import { PiggyBankIcon } from 'phosphor-react-native/src/icons/PiggyBank';
import { QuestionIcon } from 'phosphor-react-native/src/icons/Question';
import type { Label } from './types';

export const NAMES: Record<Label, string> = {
  bird: 'Chim',
  cat: 'Mèo',
  dog: 'Chó',
  chicken: 'Gà',
  fish: 'Cá',
  pig: 'Heo',
  vehicle: 'Phương tiện',
  other: 'Khác',
  'not sure': 'Không chắc chắn',
};

export const ICONS: Record<Label, Icon> = {
  bird: BirdIcon,
  cat: CatIcon,
  dog: DogIcon,
  chicken: EggIcon,
  fish: FishIcon,
  pig: PiggyBankIcon,
  vehicle: CarIcon,
  other: QuestionIcon,
  'not sure': QuestionIcon,
};
