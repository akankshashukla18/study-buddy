"""Create the small PDF of study notes used by the evaluation."""
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate

NOTES = [
    ("Supervised learning", "Supervised learning trains a model on examples that already have the right answer, called labels. Classification predicts a category, such as spam or not spam. Regression predicts a number, such as a house price. The model learns by reducing the gap between its prediction and the label."),
    ("Overfitting", "Overfitting happens when a model memorises the training data and performs badly on new data. A large gap between training accuracy and test accuracy is the usual sign. More data, a simpler model, regularisation and early stopping all help to reduce it."),
    ("Evaluation", "Precision is the share of predicted positives that are really positive. Recall is the share of real positives that the model found. The F1 score is the harmonic mean of precision and recall. Accuracy can mislead when one class is much larger than the other."),
    ("Decision trees", "A decision tree splits the data with simple questions. ID3 picks the split with the highest information gain, which is measured with entropy. A random forest trains many trees on random samples and lets them vote."),
    ("Neural networks", "A neural network passes inputs through layers of weights and activation functions. Backpropagation works out how much each weight added to the error. Gradient descent then changes the weights in small steps set by the learning rate."),
    ("Clustering", "K-means groups unlabelled points around k centres. It assigns each point to the nearest centre, moves each centre to the mean of its points and repeats. The elbow method helps to choose k. Features should be scaled first because k-means uses distance."),
    ("Transformers", "Transformers read all the tokens in a sequence together. Self-attention lets each token weigh every other token. Because order is not built in, positional encodings are added. Large language models are transformers trained to predict the next token."),
    ("Retrieval augmented generation", "Retrieval augmented generation, or RAG, finds relevant passages first and gives them to a language model with the question. It helps to ground answers in a source and lowers the risk of hallucination, but a wrong passage still leads to a wrong answer."),
]


def build(path: Path) -> Path:
    styles, story = getSampleStyleSheet(), []
    for title, body in NOTES:
        story += [Paragraph(title, styles["Heading1"]), Paragraph(body, styles["BodyText"]), PageBreak()]
    SimpleDocTemplate(str(path), pagesize=A4, title="Machine learning notes").build(story[:-1])
    return path


if __name__ == "__main__":
    print(build(Path(__file__).with_name("ml-notes.pdf")))
