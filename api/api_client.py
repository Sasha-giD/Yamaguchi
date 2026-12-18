# import requests
# import config


# class ApiClient:
#     def __init__(self, base_url: str = config.BASE_URL):
#         self.session = requests.Session()
#         self.session.headers.update({
#             "User-Agent": ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
#                            "AppleWebKit/537.36 (KHTML, like Gecko) "
#                            "Chrome/131.0 Safari/537.36"),
#             "Accept": "application/json",
#         })
#         self.base_url = base_url