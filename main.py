import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report

# Generate synthetic data
np.random.seed(42)
n_samples = 1000

# Website categories
categories = ['News', 'Sports', 'Shopping', 'Social', 'Tech', 'Finance']

# Generate sequences of visited categories
def generate_sequence(length):
    return [np.random.choice(categories) for _ in range(length)]

sequences = [generate_sequence(np.random.randint(3, 8)) for _ in range(n_samples)]

# Generate click labels (0 or 1)
clicks = np.random.randint(0, 2, n_samples)

# Create a pandas DataFrame
data = pd.DataFrame({'sequence': sequences, 'click': clicks})

# Preprocessing
# 1. Encode sequences: Convert sequences of categories to strings
data['sequence'] = data['sequence'].apply(lambda x: ' '.join(x))

# 2. Use LabelEncoder to convert category strings to numerical values
label_encoder = LabelEncoder()
all_categories = []
for seq in data['sequence']:
    all_categories.extend(seq.split())

all_categories = list(set(all_categories))
label_encoder.fit(all_categories)

def encode_sequence(sequence):
    return [label_encoder.transform([category])[0] for category in sequence.split()]

data['encoded_sequence'] = data['sequence'].apply(encode_sequence)

# 3. Pad sequences to a fixed length (e.g., maximum length in the dataset)
max_len = data['encoded_sequence'].apply(len).max()
def pad_sequence(sequence, max_len):
    return sequence + [0] * (max_len - len(sequence))

data['padded_sequence'] = data['encoded_sequence'].apply(lambda x: pad_sequence(x, max_len))

# Convert padded sequences to numpy array
X = np.array(data['padded_sequence'].tolist())
y = data['click'].values

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale the data
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train a simple Naive Bayes classifier
model = GaussianNB()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print(f"Accuracy: {accuracy}")
print(f"Classification Report:\n{report}")