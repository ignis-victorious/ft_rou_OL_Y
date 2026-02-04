#
#  Import LIBRARIES
import flet as ft

#  Import FILES
from pages import login_page, profile_page

#  ____________________
#


def main(page: ft.Page) -> None:
    page.window.height = 800
    page.window.width = 412
    page.window.title_bar_hidden = True
    page.window.alignment = ft.Alignment.CENTER
    page.fonts = {"ubuntu-sans": "assets/UbuntuSans-Regular.ttf"}
    page.theme = ft.Theme(font_family="ubuntu-sans")

    def route_change(e: ft.RouteChangeEvent) -> None:
        if page.route == "/":
            login_page.login_page(page=page)
        elif page.route == "/profile":
            profile_page.profile_page(page=page)

        page.update()

    page.on_route_change = route_change
    page.go(route="/")


if __name__ == "__main__":
    ft.run(main=main)

# async def main(page: ft.Page) -> None:
#     # setup page properties - mobile approach
#     page.window.height = 800
#     page.window.width = 412
#     page.window.title_bar_hidden = True
#     page.window.alignment = ft.Alignment.CENTER
#     page.fonts = {"ubuntu-sans": "Ubuntusans-Regular.ttf"}
#     page.theme = ft.Theme(font_family="ubuntu-sans")

#     async def route_change(e: ft.RouteChangeEvent) -> None:
#         print("Inside route_change")
#         page.views.clear()  # Good practice to clear views on route change

#         if page.route == "/":
#             # the first route is the login page - If login_page is async, use await here
#             login_page.login_page(page=page)
#         elif page.route == "/profile":
#             profile_page.profile_page(page=page)

#         page.update()  # Use the async update method - dont forget page.update
#         # await page.update()  # Use the async update method - dont forget page.update
#         # pass

#     print("Just a print")
#     page.on_route_change = route_change

#     print("Navigating to home...")
#     # Use go() and await it to resolve the "unused-coroutine"
#     page.go(route="/")
#     print("Navigating away...")
#     # await page.go(route="/")

#     # page.push_route(route="/")


# if __name__ == "__main__":
#     print("Inside main")
#     ft.run(main=main)


#
#  Import LIBRARIES
# import flet as ft
#  Import FILES
#  ____________________
#
