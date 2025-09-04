from langchain.chains import Chain

class CustomChain(Chain):
    def __init__(self, some_parameter):
        super().__init__()
        self.some_parameter = some_parameter

    def _call(self, inputs):
        # Implement your custom logic here
        result = self.some_parameter + inputs
        return result

def another_custom_function(data):
    # Additional custom processing logic
    processed_data = data * 2  # Example processing
    return processed_data