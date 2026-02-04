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


# def login_page(page) -> None:
#     print("Inside Login")
#     # 'page' is a parameter similar to "context", in flutter
#     # page setup & properties
#     page.gcolor = "white"
#     page.views.clear()  # clear the view on the view tree page
#     page.views.append(  # add a new view to the tree page.
#         # ft.View() is similar to materialapp and scaffold in flutter
#         ft.View(
#             route="/",  # Defining the the route first
#             spacing=0,
#             padding=0,
#             bgcolor="white",
#             appbar=ft.AppBar(
#                 color="yellow",
#                 bgcolor="yellow",
#                 elevation=0,
#                 elevation_on_scroll=1,
#                 shadow_color="transparent",
#                 title_spacing=1.2,
#             ),
#             # controls are the widgets/controls on the view, it works in a column by default like page
#             controls=[
#                 ft.Container(
#                     expand=1,
#                     expand_loose=True,
#                     bgcolor="yellow",
#                     alignment=ft.Alignment.CENTER,
#                     content=ft.Container(
#                         content=ft.Image(
#                             src="/Volumes/ext/edu/py/flet/routing/ft_rou_OL_Y/src/assets/police_bg.png",
#                             # src="../assets/images/police_bg.png",
#                             # fit=ft.ImageFit.COVER),
#                         ),
#                         width=200,
#                         height=200,
#                     ),
#                 ),
#                 ft.Container(
#                     expand=1,
#                     bgcolor="white",
#                     padding=ft.Padding.symmetric(horizontal=14, vertical=10),
#                     content=ft.Column(
#                         controls=[
#                             SizedBox(height=15),
#                             ft.Text(
#                                 value="Save Up To $250 Over\n 12 Months With It",
#                                 color="black",
#                                 weight=ft.FontWeight.BOLD,
#                                 size=32,
#                                 text_align=ft.TextAlign.CENTER,
#                             ),
#                             SizedBox(height=10),
#                             ft.Text(
#                                 value="You 'll also save 10$/mth for 12 Months With It",
#                                 color=ft.Colors.BLACK38,
#                                 weight=ft.FontWeight.W_400,
#                                 size=16,
#                                 text_align=ft.TextAlign.CENTER,
#                             ),
#                             ft.GestureDetector(
#                                 content=ft.Container(
#                                     alignment=ft.Alignment.CENTER,
#                                     width=300,
#                                     content=ft.Text(value="Login", color="white", size=18, weight=ft.FontWeight.BOLD),
#                                     border_radius=32,
#                                     padding=18,
#                                     bgcolor="black",
#                                 ),
#                                 on_tap=lambda _: page.push_route("/profile"),
#                             ),
#                         ],
#                         tight=True,
#                         spacing=10,
#                         alignment=ft.MainAxisAlignment.START,
#                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                     ),
#                 ),
#             ],
#         )
#     )
#     print("last profile")


def login_page(page: ft.Page) -> None:
    page.bgcolor = "white"
    page.views.clear()
    page.views.append(
        ft.View(
            route="/",
            spacing=0,
            padding=0,
            bgcolor="white",
            appbar=ft.AppBar(
                color="yellow",
                bgcolor="yellow",
                elevation=0,
                elevation_on_scroll=1,
                shadow_color="transparent",
                title_spacing=1.2,
            ),
            controls=[
                ft.Container(
                    # width=float('inf'),height=float('inf'),
                    expand=1,
                    expand_loose=True,
                    bgcolor="yellow",
                    content=ft.Container(
                        content=ft.Image(
                            src="../assets/police_bg.png",
                            # fit=ft.ImageFit.COVER
                        ),
                        width=200,
                        height=200,
                    ),
                    alignment=ft.Alignment.CENTER,
                ),
                ft.Container(
                    #     # height=float('inf'), width=float('inf'),
                    expand=1,
                    bgcolor="white",
                    padding=ft.Padding.symmetric(horizontal=14, vertical=10),
                    content=ft.Column(
                        controls=[
                            ft.Container(height=15),
                            ft.Text(
                                value="Save Up To $250 Over\n 12 Months With It",
                                color="black",
                                weight=ft.FontWeight.BOLD,
                                size=32,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Container(height=15),
                            ft.Text(
                                value="You'll also save 10$/mth for 12 months + an additional ongoing 10$/mth",
                                text_align=ft.TextAlign.CENTER,
                                color=ft.Colors.BLACK_38,
                                size=16,
                                weight=ft.FontWeight.W_400,
                            ),
                            ft.Container(height=60),
                            ft.GestureDetector(
                                content=ft.Container(
                                    alignment=ft.Alignment.CENTER,
                                    width=300,
                                    content=ft.Text(value="Login ", color="white", size=18, weight=ft.FontWeight.BOLD),
                                    border_radius=32,
                                    padding=18,
                                    bgcolor="black",
                                ),
                                on_tap=lambda _: page.go(route="/profile"),
                            ),
                        ],
                        tight=True,
                        spacing=10,
                        alignment=ft.MainAxisAlignment.START,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
            ],
        )
    )
