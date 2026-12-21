# Google Colab setup

The repository includes a notebook at `notebooks/Jarvis_First_Cloud_Experiment.ipynb`.

## Open it in Colab

1. Open the notebook file in the GitHub repository.
2. Choose **Open in Colab** if the option is shown, or use this URL:
   https://colab.research.google.com/github/Sivapapa/jarvis-ai-core1/blob/main/notebooks/Jarvis_First_Cloud_Experiment.ipynb
3. In Colab, choose **Runtime → Change runtime type → T4 GPU** if a GPU option is available. Free GPU availability and limits vary.
4. Run the cells from top to bottom. If a cell errors, stop and share the complete error.
5. At the end, mount Google Drive when prompted. The notebook copies the smoke-test checkpoint into `MyDrive/Jarvis/checkpoints`.

## Important

The notebook creates a small synthetic corpus solely to test the training pipeline. It is not a real dataset and cannot create a capable assistant. Do not use private conversations or unlicensed material for training. The checkpoint is a temporary experiment artifact, not a finished Jarvis model.
