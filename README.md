# Machine Learning Coursework

University coursework in deep learning, classical machine learning, databases and networking. Notebook outputs are removed to keep the repository small.

## Deep learning

| Notebook | Approach |
|---|---|
| `cnn-assignments/Animal_10_transfer_learning.ipynb` | Transfer learning with MobileNetV2 |
| `cnn-assignments/Intel_image_classification.ipynb` | Convolutional network for scene images |
| `ccn-lab/CNN on CIFAR-10 Dataset.ipynb` | Convolutional network on CIFAR-10 |
| `semester-6-projects/Dogs_and_cats.ipynb` | Binary image classifier |
| `semester-6-projects/brain_tumor_model.ipynb` | Brain tumour image classification (includes VGG16) |

## Classical machine learning

| Notebook | Approach |
|---|---|
| `cnn-assignments/Breast_cancer_classification.ipynb` | Random forest |
| `cnn-assignments/Fake_news_detection.ipynb` | TF-IDF text classification |
| `cnn-assignments/Taxi_fare_prediction.ipynb` | Linear regression |
| `semester-7-lab-practice/` | Regression labs |

## Other

| Path | Topic |
|---|---|
| `portfolio-chatbot/` | LangChain and Groq chat over a PDF. It uses placeholder (`FakeEmbeddings`) vectors, so retrieval is not semantic |
| `dbms-lab/` | SQL exercises |
| `ccn-lab/SubnettingCode.txt` | IP subnetting in Python |
| `speech-recognition/` | Speech recognition and text-to-speech scripts |
| `practice/` | Small Python exercises |

## Running

Most notebooks were written for Google Colab and download their data through `kagglehub` or similar. Install the packages imported at the top of a notebook, then run it cell by cell. Datasets are not included. These models are learning exercises and are not validated for medical or other real-world use.
