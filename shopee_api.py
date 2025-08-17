import requests

class ShopeeAPI:
    def __init__(self, partner_id, partner_key, redirect_url):
        self.partner_id = partner_id
        self.partner_key = partner_key
        self.redirect_url = redirect_url

    def get_auth_url(self):
        return f"https://partner.shopeemobile.com/api/v2/shop/auth_partner?id={self.partner_id}&redirect={self.redirect_url}"

    def get_orders(self, access_token, shop_id):
        # Placeholder - aqui faria requisições reais na API Shopee
        return []