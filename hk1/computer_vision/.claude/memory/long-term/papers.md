# CVF Open Access papers, 2022–2026

Searched 2026-11-26 at the user's request. A selection, not a full survey. Descriptions come from search summaries; the papers were not read. Base URL: https://openaccess.thecvf.com/content/

## Classification and backbones

- ConvNeXt, CVPR 2022: modernized pure ConvNet. `CVPR2022/html/Liu_A_ConvNet_for_the_2020s_CVPR_2022_paper.html`
- ConvNeXt V2, CVPR 2023: co-designed with masked autoencoder pretraining. `CVPR2023/html/Woo_ConvNeXt_V2_Co-Designing_and_Scaling_ConvNets_With_Masked_Autoencoders_CVPR_2023_paper.html`
- FasterNet, CVPR 2023: partial convolution for speed. `CVPR2023/html/Chen_Run_Dont_Walk_Chasing_Higher_FLOPS_for_Faster_Neural_Networks_CVPR_2023_paper.html`
- iCLIP, CVPR 2023: text encoder as classifier. `CVPR2023/papers/Wei_iCLIP_Bridging_Image_Classification_and_Contrastive_Language-Image_Pre-Training_for_Visual_CVPR_2023_paper.pdf`
- RepViT, CVPR 2024 (main project article): lightweight CNN using ViT design ideas. `CVPR2024/html/Wang_RepViT_Revisiting_Mobile_CNN_From_ViT_Perspective_CVPR_2024_paper.html`. Abstract, intro and method were read from https://arxiv.org/html/2307.09283v8 (CVF blocks automated fetches). Goal: improve MobileNetV3 with lightweight-ViT designs. No distillation: baseline 71.5% (1.01 ms) → RepViT 77.4% (0.87 ms). With distillation, M1.0: 80.0% at 1.0 ms (iPhone 12, ImageNet-1K). Official repo https://github.com/THU-MIG/RepViT (README read: PyTorch, Python 3.8, Apache-2.0 label, pretrained weights; training shown on 8 GPUs with ImageNet; no custom-dataset fine-tuning guide).
- StarNet (Rewrite the Stars), CVPR 2024: element-wise multiplication, compact network. `CVPR2024/html/Ma_Rewrite_the_Stars_CVPR_2024_paper.html`
- TinyNeXt, ICCV 2025: about 1.0M parameters, 71.5% ImageNet top-1. `ICCV2025/papers/Zeng_An_Efficient_Hybrid_Vision_Transformer_for_TinyML_Applications_ICCV_2025_paper.pdf`
- Few-shot fine-grained part matching, CVPR 2025 workshop. `CVPR2025W/FGVC/papers/Black_Fine-grained_Few-Shot_Classification_with_Part_Matching_CVPRW_2025_paper.pdf`
- Discrete diffusion classification, CVPR 2026. `CVPR2026/papers/Belhasin_Advancing_Image_Classification_with_Discrete_Diffusion_Classification_Modeling_CVPR_2026_paper.pdf`

## Augmentation

- Diff-Mix, CVPR 2024: diffusion-based inter-class mixing. `CVPR2024/html/Wang_Enhance_Image_Classification_via_Inter-Class_Image_Mixup_with_Diffusion_Model_CVPR_2024_paper.html`
- DiffuseMix, CVPR 2024: label-preserving diffusion augmentation. `CVPR2024/html/Islam_DiffuseMix_Label-Preserving_Data_Augmentation_with_Diffusion_Models_CVPR_2024_paper.html`

## Other course topics

- MAE, CVPR 2022 (self-supervised). `CVPR2022/html/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.html`
- Restormer, CVPR 2022 (denoising, deblurring). `CVPR2022/html/Zamir_Restormer_Efficient_Transformer_for_High-Resolution_Image_Restoration_CVPR_2022_paper.html`
- YOLOv7, CVPR 2023 (detection). `CVPR2023/html/Wang_YOLOv7_Trainable_Bag-of-Freebies_Sets_New_State-of-the-Art_for_Real-Time_Object_Detectors_CVPR_2023_paper.html`
- Segment Anything, ICCV 2023 (segmentation). `ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf`
- RT-DETR, CVPR 2024 (detection). `CVPR2024/html/Zhao_DETRs_Beat_YOLOs_on_Real-time_Object_Detection_CVPR_2024_paper.html`
