from functools import cache
from operator import mul, sub

class Solution:
    def shoppingOffers(self, price, special, needs):

        @cache
        def dfs(needs):
            cost = sum(map(mul, needs, price))

            for offer in special:
                items = offer[:-1]
                offerPrice = offer[-1]

                remaining = tuple(map(sub, needs, items))

                if min(remaining) >= 0:
                    cost = min(cost, dfs(remaining) + offerPrice)

            return cost

        return dfs(tuple(needs))
