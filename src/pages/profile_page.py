#
#  Import LIBRARIES
import flet as ft

#  Import FILES
#  ____________________
#


# class SizedBox(ft.Container):
#     def __init__(
#         self,
#         height: float | None = None,
#         width: float | None = None,
#         child: ft.Text | None = None,
#     ) -> None:
#         super().__init__()
#         self.width = width
#         self.height = height
#         self.content = child


# def profile_page(page) -> None:
#     print("Inside profile")
#     page.views.clear()
#     page.views.append(
#         ft.View(
#             # Route first
#             route="/profile",
#             spacing=0,
#             padding=0,
#             bgcolor="white",
#             appbar=ft.AppBar(
#                 bgcolor="white",
#                 leading=ft.Container(
#                     padding=5,
#                     content=ft.Button(
#                         # to go back to the login page
#                         on_click=lambda _: page.push_route("/"),
#                         height=18,
#                         width=18,
#                         style=ft.ButtonStyle(shape=ft.CircleBorder(), color="black", bgcolor="black"),
#                         content=ft.Icon(icon=ft.Icons.CHEVRON_LEFT_ROUNDED, color="white", size=18),
#                     ),
#                 ),
#                 title=ft.Text(
#                     value="Profile",
#                     color="black",
#                     size=24,
#                     weight=ft.FontWeight.BOLD,
#                 ),
#                 center_title=True,
#             ),
#             controls=[
#                 # all the actual page widget here, in column format
#                 ft.Container(
#                     expand=True,
#                     alignment=ft.Alignment.CENTER,
#                     content=ft.Column(
#                         controls=[
#                             SizedBox(height=25),
#                             ft.Container(
#                                 width=200,
#                                 height=200,
#                                 border_radius=200,
#                                 bgcolor="yellow",
#                                 content=ft.Image(
#                                     src="/Volumes/ext/edu/py/flet/routing/ft_rou_OL_Y/src/assets/avatar_image2.png",
#                                     # src="../assets/avatar_image2.png",
#                                 ),  # fit=ft.ImageFit.COVER),
#                             ),
#                             SizedBox(height=10),
#                             ft.Text(
#                                 value="Alexandra Jamie",
#                                 size=18,
#                                 weight=ft.FontWeight.BOLD,
#                                 color=ft.Colors.BLACK87,
#                                 text_align=ft.TextAlign.CENTER,
#                                 # spans=[
#                                 #     ft.TexSpan("\n Hi I'm Jamie. Age: 23 Nationality: NG", style=ft.Textstyle(size=14, color=ft.Colors.BLACK38, weight=ft.Fontweight.W_400)
#                                 #     )
#                                 # ],
#                             ),
#                             SizedBox(height=10),
#                             ft.IconButton(
#                                 ft.Icons.CHEVRON_LEFT_ROUNDED,
#                                 icon_color="white",
#                                 tooltip=ft.Tooltip(message="Go Back"),
#                                 bgcolor="black",
#                                 icon_size=64,
#                                 # now the on_click function its a lambda fuction running page.push_route() which will navigate back to  the previous page
#                                 on_click=lambda _: page.push_route("/"),
#                             ),
#                         ],
#                         alignment=ft.MainAxisAlignment.CENTER,
#                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                     ),
#                 )
#             ],
#         )
#     )
#     print("last Login")


class SizedBox(ft.Container):
    def __init__(self, height: int = 0, width: int = 0, child: ft.Text | None = None) -> None:
        super().__init__()
        self.height = height
        self.width = width
        self.content = child


def profile_page(page: ft.Page):
    page.views.clear()
    page.views.append(
        ft.View(
            route="/profile",
            spacing=0,
            padding=0,
            bgcolor="white",
            appbar=ft.AppBar(
                bgcolor="white",
                leading=ft.Container(
                    padding=5,
                    content=ft.ElevatedButton(
                        on_click=lambda _: page.push_route(route="/"),
                        # on_click=lambda _: page.go(route="/"),
                        height=18,
                        width=18,
                        style=ft.ButtonStyle(shape=ft.CircleBorder(), color="black", bgcolor="black"),
                        content=ft.Icon(icon=ft.Icons.CHEVRON_LEFT_ROUNDED, color="white", size=18),
                    ),
                ),
                title=ft.Text(
                    value="Profile",
                    color="black",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),
                center_title=True,
            ),
            controls=[
                ft.Container(
                    expand=True,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        controls=[
                            SizedBox(height=25),
                            ft.Container(
                                width=200,
                                height=200,
                                border_radius=200,
                                bgcolor="yellow",
                                content=ft.Image(
                                    src="../assets/avatar_image2.png",
                                    # fit=ft.ImageFit.COVER
                                ),
                            ),
                            SizedBox(height=10),
                            ft.Text(
                                value="Alexdra Jamie",
                                size=18,
                                weight=ft.FontWeight.BOLD,
                                color=ft.Colors.BLACK_87,
                                text_align=ft.TextAlign.CENTER,
                                spans=[
                                    ft.TextSpan(
                                        text="\n HI I'm Jamie. Age : 23 Nationality : SA",
                                        style=ft.TextStyle(
                                            size=14, color=ft.Colors.BLACK_38, weight=ft.FontWeight.W_400
                                        ),
                                    )
                                ],
                            ),
                            SizedBox(height=40),
                            ft.IconButton(
                                ft.Icons.CHEVRON_LEFT_ROUNDED,
                                icon_color="white",
                                tooltip=ft.Tooltip(message="Go Back"),
                                bgcolor="black",
                                icon_size=64,
                                on_click=lambda _: page.push_route(route="/"),
                                # on_click=lambda _: page.go(route="/"),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                )
            ],
        )
    )
