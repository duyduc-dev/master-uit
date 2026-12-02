import { BirdIcon } from "@phosphor-icons/react/dist/csr/Bird";
import { CarIcon } from "@phosphor-icons/react/dist/csr/Car";
import { CatIcon } from "@phosphor-icons/react/dist/csr/Cat";
import { DogIcon } from "@phosphor-icons/react/dist/csr/Dog";
import { EggIcon } from "@phosphor-icons/react/dist/csr/Egg";
import { FishIcon } from "@phosphor-icons/react/dist/csr/Fish";
import { PiggyBankIcon } from "@phosphor-icons/react/dist/csr/PiggyBank";
import { QuestionIcon } from "@phosphor-icons/react/dist/csr/Question";
import type { Icon } from "@phosphor-icons/react";
import type { Label } from "@/types";

export const NAMES: Record<Label, string> = {
  bird: "Chim",
  cat: "Mèo",
  dog: "Chó",
  chicken: "Gà",
  fish: "Cá",
  pig: "Heo",
  vehicle: "Phương tiện",
  other: "Khác",
  "not sure": "Không chắc chắn",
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
  "not sure": QuestionIcon,
};
