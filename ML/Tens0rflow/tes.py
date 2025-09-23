import tensorflow as tf
from tensorflow.keras import layers, models
import matplotlib.pyplot as plt

# Load dataset (MNIST is built in)
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# Normalize data
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0
print("hello")

# Reshape data 
x_train = x_train.reshape(-1, 28, 28, 1)
x_test = x_test.reshape(-1, 28, 28, 1)

# Build CNN model (fixed warning)
model = models.Sequential([
    layers.Input(shape=(28, 28, 1)),             # ✅ define input explicitly
    layers.Conv2D(32, (3, 3), activation='relu'), 
    layers.MaxPooling2D((2, 2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])
history = model.fit(x_train, y_train, epochs=5, batch_size=64, validation_data= (x_test, y_test),verbose=1)
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
print('\nTest accuracy:', round(test_acc*100,2), "%")

predictions = model.predict(x_test[:1])
predicted_label = predictions.argmax()

plt.imshow(x_test[0].reshape(28, 28), cmap='gray')
plt.title(f"Prediction: " + str(predicted_label))
plt.axis('off')
plt.show() 