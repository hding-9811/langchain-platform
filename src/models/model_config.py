# model_config.py

class ModelConfig:
    def __init__(self, model_name: str, learning_rate: float, epochs: int):
        self.model_name = model_name
        self.learning_rate = learning_rate
        self.epochs = epochs

    def display_config(self):
        return {
            "model_name": self.model_name,
            "learning_rate": self.learning_rate,
            "epochs": self.epochs
        }

# Example of default configuration
default_config = ModelConfig(model_name="LangChainModel", learning_rate=0.001, epochs=10)