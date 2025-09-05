# Python Tech Quiz
Questions = ("A self driving car needs to detect pedestrians and make safe lane changes.Which AI concept is being applied here ?",
             "Which algorithm is a non parametric approach for supervised learning ?",
             "A company wants to automate its email filtering system to reduce spam.Which AI technique would u recommend ?",
             "You are working on a deep learning project to generate music.Which type of neural network would be best suited for this task ?",
             "You are developing an image classification software that can identify specific objects.Which AI subset would you use ?",
             "Which of these is not a common application of unsupervised learning ?",
             "What technique is used to predict the price of a house based on its features ?",
             "You are training deep learning model to predict stock prices.Which type of data is an example of this ?",
             )

Options =  (("A :Machine Learning","B :Deep Learning","C :Natural Language Processing","D :Artificial Intelligence"),
           ("A :K-Nearest Neighbours","B :Linear Progression","C :Decision Trees","D :Random Forest"),
           ("A :Natural Language Processing","B :Deep Learning","C :Reinforcement Learning","D :Machine Learning"),
           ("A :Recurent Neural Network","B :Autoencoder","C :Convolutional Neural Network ","D :Feedforward Neural Network"),
           ("A :Machine Learning","B :NLP","C :Reinforcement Learning ","D :Deep Learning"),
           ("A :Targeted marketing campaigns","B :Outlier Detection","C :Customer Segmentation","D :Spam detection"),
           ("A :Regression","B :Time Series Analysis","C :Clustering","D :Classification"),
           ("A :Sequential data ","B :Time Series data","C :Text data","D :Image data"))
           

Answers = ("D","A","A","A","D","D","A","B")

Guesses = []

score = 0
question_num = 0 
for question in Questions:
    print("--------------------------------")
    print(question)
    for option in Options[question_num]:
        print(option)
    guess = input("ENTER (A,B,C,D):").upper()
    Guesses.append(guess)
    if guess == Answers[question_num]:
        score +=1
        print("CORRECT!!")
    else:
        print("OOPSS!! INCORRECT")

    question_num +=1    

