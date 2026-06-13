# Face Mask Detection - Training Script
# Standalone script to train the CNN model on a real dataset

import os
import numpy as np
import cv2
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

IMG_SIZE = 128
EPOCHS = 20
BATCH_SIZE = 32
MODEL_PATH = "mask_detector_model.keras"


def load_dataset(data_dir):
    """
    Load and preprocess the face mask dataset.
    
    Expected directory structure:
    data_dir/
        with_mask/
            img1.jpg
            img2.jpg
            ...
        without_mask/
            img1.jpg
            img2.jpg
            ...
    """
    categories = ["with_mask", "without_mask"]
    X = []
    y = []

    for label, category in enumerate(categories):
        category_path = os.path.join(data_dir, category)
        if not os.path.exists(category_path):
            logger.warning(f"Directory not found: {category_path}")
            continue

        for img_name in os.listdir(category_path):
            img_path = os.path.join(category_path, img_name)
            try:
                img = cv2.imread(img_path)
                if img is None:
                    continue
                img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                img = img / 255.0
                X.append(img)
                y.append(label)
            except Exception as e:
                logger.warning(f"Error loading {img_path}: {e}")

    X = np.array(X, dtype=np.float32)
    y = np.array(y, dtype=np.float32)
    logger.info(f"Loaded {len(X)} images: {sum(y==0)} without mask, {sum(y==1)} with mask")
    return X, y


def build_model():
    """Build CNN architecture for mask detection."""
    model = keras.Sequential([
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_SIZE, IMG_SIZE, 3)),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        layers.Conv2D(256, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        layers.Flatten(),
        layers.Dense(512, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.3),
        layers.Dense(1, activation='sigmoid')
    ])

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    return model


def plot_training_history(history):
    """Plot training and validation accuracy/loss curves."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Accuracy
    ax1.plot(history.history['accuracy'], label='Train Accuracy', linewidth=2)
    ax1.plot(history.history['val_accuracy'], label='Val Accuracy', linewidth=2)
    ax1.set_title('Model Accuracy', fontsize=14)
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Accuracy')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Loss
    ax2.plot(history.history['loss'], label='Train Loss', linewidth=2)
    ax2.plot(history.history['val_loss'], label='Val Loss', linewidth=2)
    ax2.set_title('Model Loss', fontsize=14)
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Loss')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('training_history.png', dpi=150, bbox_inches='tight')
    plt.close()
    logger.info("Training history plot saved to training_history.png")


def train(data_dir=None):
    """
    Train the model. If data_dir is None, uses synthetic data.
    """
    if data_dir and os.path.exists(data_dir):
        X, y = load_dataset(data_dir)
    else:
        logger.info("No dataset found. Generating synthetic data for demonstration...")
        X, y = [], []
        for i in range(500):
            img = np.random.randint(0, 255, (IMG_SIZE, IMG_SIZE, 3), dtype=np.uint8)
            if i % 2 == 0:
                cv2.rectangle(img, (20, 64), (108, 120), (255, 100, 50), -1)
                label = 1
            else:
                cv2.circle(img, (64, 80), 30, (100, 200, 255), -1)
                label = 0
            X.append(img / 255.0)
            y.append(label)
        X = np.array(X, dtype=np.float32)
        y = np.array(y, dtype=np.float32)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    logger.info(f"Train: {len(X_train)}, Test: {len(X_test)}")

    model = build_model()
    model.summary(print_fn=logger.info)

    # Callbacks
    callbacks = [
        keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True, monitor='val_loss'),
        keras.callbacks.ReduceLROnPlateau(factor=0.5, patience=3, min_lr=1e-6),
    ]

    history = model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        callbacks=callbacks,
        verbose=1
    )

    # Evaluate
    test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
    logger.info(f"Test Accuracy: {test_acc:.4f}")
    logger.info(f"Test Loss: {test_loss:.4f}")

    # Save
    model.save(MODEL_PATH)
    logger.info(f"Model saved to {MODEL_PATH}")

    # Plot
    plot_training_history(history)

    return model, history


if __name__ == "__main__":
    import sys
    data_dir = sys.argv[1] if len(sys.argv) > 1 else None
    train(data_dir)
