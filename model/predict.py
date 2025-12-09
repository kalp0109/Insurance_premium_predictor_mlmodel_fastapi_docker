import pickle
import pandas as pd


#importing ml model

with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

Model_version = '1.0.0'

class_labels = model.classes_.tolist()


def predict_output(user_input:dict):

    df = pd.DataFrame([user_input])

    predicted_class = model.predict(df)[0]

    probabilites = model.predict_proba(df)[0]
    
    confidence= max(probabilites)


    class_probs = dict(zip(class_labels, map(lambda p:round(p,4),probabilites)))

    return {
        'predicted category':predicted_class,
        'confidence':round(confidence,4),
        'class_probabilities': class_probs
    }


