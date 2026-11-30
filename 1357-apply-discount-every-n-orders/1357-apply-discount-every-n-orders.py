class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0
        self.prices = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = 0

        for p, a in zip(product, amount):
            bill += self.prices[p] * a

        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)