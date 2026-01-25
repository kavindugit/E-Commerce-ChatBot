from semantic_router import Route, RouteLayer
from semantic_router.encoders import HuggingFaceEncoder


encoder = HuggingFaceEncoder(
    model_name='sentence-transformers/all-MiniLM-L6-v2'
)

faq = Route(
    name='faq',
    utterances=[
        "What is the return policy of the products?",
        "Do I get discount with the HDFC credit card?",
        "How can I track my order?",
        "What payment methods are accepted?",
        "How long does it take to process a refund?"
    ]
)

sql = Route(
    name='sql',
    utterances=[
        "I want to buy nike shoes that have 50% discount",
        "Are their any sheoes under $100 from adidas?",
        "Show me all products that are in stock and cost less than $50",
        "Are their any puma shoes available in size 10?",
        "What is the price of puma running shoes?"
    ]
)

routes = [faq,sql]

router = RouteLayer(routes=routes , encoder=encoder )

if __name__ == "__main__":
    print(router("What is the return policy of the products?").name)
    print(router("I want to buy nike shoes that have rating higher than 4.o").name)