"""
SnapCode FX - Mobile Android Application
Smart QR Video Templates & Hyperlocal Freelance Editor Marketplace
Built with Python & Flet (Flutter Core)
Created & Developed by Sunil
"""

import flet as ft
from data import TEMPLATES_DATA, EDITORS_DATA, DEFAULT_USER
from qr_engine import generate_template_qr
from geo_radar import filter_editors_by_radius, calculate_distance, DEFAULT_USER_LOCATION

def main(page: ft.Page):
    page.title = "SnapCode FX - Smart QR Video & Hyperlocal Marketplace"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0B0F19"
    page.padding = 0
    page.window.width = 420
    page.window.height = 840
    page.window.resizable = True

    # User State
    user_state = dict(DEFAULT_USER)
    current_radius = 5.0
    selected_specialty = "All"
    selected_template_category = "All"

    # UI Notifications
    def show_snackbar(message: str, bgcolor: str = "#8B5CF6"):
        snack = ft.SnackBar(
            content=ft.Text(message, color=ft.Colors.WHITE, weight=ft.FontWeight.W_500),
            bgcolor=bgcolor,
            duration=3000,
        )
        page.overlay.append(snack)
        snack.open = True
        page.update()

    # Claim Daily Bonus Modal / Action
    def claim_daily_bonus(e):
        if not user_state.get("daily_claimed", False):
            user_state["coins"] += 50
            user_state["daily_claimed"] = True
            coins_badge_text.value = f"{user_state['coins']} Coins"
            wallet_coins_text.value = str(user_state["coins"])
            discount_equivalent_text.value = f"₹{user_state['coins'] // 10} Discount Value"
            page.update()
            show_snackbar("🎉 50 Daily Login Coins claimed successfully!", "#10B981")
        else:
            show_snackbar("Aaj ke 50 daily coins already claimed hain! Kal dobara aaiye.", "#F59E0B")

    # Header Coins Badge
    coins_badge_text = ft.Text(f"{user_state['coins']} Coins", color="#F59E0B", weight=ft.FontWeight.BOLD, size=13)
    
    # -------------------------------------------------------------
    # QR MODAL DIALOG
    # -------------------------------------------------------------
    def open_qr_dialog(template_item):
        qr_b64 = generate_template_qr(template_item["qr_link"])
        
        dlg = ft.AlertDialog(
            bgcolor="#161F30",
            title=ft.Row([
                ft.Icon(ft.Icons.QR_CODE_ROUNDED, color="#8B5CF6"),
                ft.Text("Smart QR Preset", color=ft.Colors.WHITE, size=18, weight=ft.FontWeight.BOLD),
            ], alignment=ft.MainAxisAlignment.START),
            content=ft.Container(
                width=320,
                content=ft.Column([
                    ft.Text(template_item["title"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=15),
                    ft.Container(
                        content=ft.Text(f"Preset for {template_item['app_target']}", color="#06B6D4", size=12),
                        bgcolor="#0e2338",
                        padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                        border_radius=6,
                    ),
                    ft.Container(height=10),
                    ft.Container(
                        alignment=ft.Alignment(0, 0),
                        content=ft.Image(src=f"data:image/png;base64,{qr_b64}", width=210, height=210, fit=ft.BoxFit.CONTAIN),
                        padding=12,
                        bgcolor=ft.Colors.WHITE,
                        border_radius=12,
                    ),
                    ft.Container(height=8),
                    ft.Text("📱 Point camera or CapCut/VN scanner to import", color="#94A3B8", size=11, text_align=ft.TextAlign.CENTER),
                    ft.Container(height=12),
                    ft.FilledButton(
                        f"Direct 1-Tap Open in {template_item['app_target']}",
                        icon=ft.Icons.OPEN_IN_NEW_ROUNDED,
                        style=ft.ButtonStyle(bgcolor="#8B5CF6", color=ft.Colors.WHITE),
                        on_click=lambda _: show_snackbar(f"Opening deep link: {template_item['qr_link']}", "#06B6D4")
                    )
                ], tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda _: close_dialog(dlg))
            ]
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    def open_guide_dialog(template_item):
        steps_col = ft.Column([
            ft.Text(f"⏱️ 30-Second Guide: {template_item['title']}", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=16),
            ft.Container(height=6),
            ft.Text(template_item["description"], color="#94A3B8", size=13),
            ft.Divider(color="#334155"),
        ], tight=True)

        for step in template_item["guide_steps"]:
            steps_col.controls.append(
                ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.CHECK_CIRCLE_ROUNDED, color="#10B981", size=18),
                        ft.Container(width=8),
                        ft.Text(step, color="#F8FAFC", size=13, expand=True),
                    ]),
                    padding=ft.Padding.symmetric(vertical=4),
                )
            )

        dlg = ft.AlertDialog(
            bgcolor="#161F30",
            title=ft.Row([
                ft.Icon(ft.Icons.PLAY_CIRCLE_FILL_ROUNDED, color="#06B6D4"),
                ft.Text("Step-by-Step Tutorial", color=ft.Colors.WHITE, size=18, weight=ft.FontWeight.BOLD),
            ]),
            content=ft.Container(width=340, content=steps_col),
            actions=[
                ft.FilledButton(
                    "Get Preset QR", 
                    icon=ft.Icons.QR_CODE, 
                    style=ft.ButtonStyle(bgcolor="#8B5CF6", color=ft.Colors.WHITE),
                    on_click=lambda _: [close_dialog(dlg), open_qr_dialog(template_item)]
                ),
                ft.TextButton("Dismiss", on_click=lambda _: close_dialog(dlg))
            ]
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    def close_dialog(dlg):
        dlg.open = False
        page.update()

    # -------------------------------------------------------------
    # EDITOR DETAILS & ORDER MODAL
    # -------------------------------------------------------------
    def open_editor_profile(editor):
        dist = calculate_distance(DEFAULT_USER_LOCATION, editor["coords"])
        
        dlg = ft.AlertDialog(
            bgcolor="#161F30",
            title=ft.Row([
                ft.CircleAvatar(foreground_image_src=editor["avatar"], radius=22),
                ft.Container(width=10),
                ft.Column([
                    ft.Text(editor["name"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=15),
                    ft.Text(f"📍 {dist} km away • {editor['delivery_time']}", color="#06B6D4", size=12),
                ], spacing=2, tight=True)
            ]),
            content=ft.Container(
                width=340,
                content=ft.Column([
                    ft.Text(editor["bio"], color="#94A3B8", size=12),
                    ft.Container(height=8),
                    # Social Proof
                    ft.Container(
                        bgcolor="#0B0F19",
                        padding=10,
                        border_radius=8,
                        content=ft.Row([
                            ft.Column([
                                ft.Row([ft.Icon(ft.Icons.CAMERA_ALT_ROUNDED, color="#EC4899", size=16), ft.Text("Instagram", color="#94A3B8", size=11)]),
                                ft.Text(editor["instagram"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=12),
                                ft.Text(f"{editor['insta_followers']} Followers", color="#10B981", size=11),
                            ], spacing=2),
                            ft.Container(width=1, height=45, bgcolor="#334155"),
                            ft.Column([
                                ft.Row([ft.Icon(ft.Icons.SMART_DISPLAY_ROUNDED, color="#EF4444", size=16), ft.Text("YouTube", color="#94A3B8", size=11)]),
                                ft.Text(editor["youtube"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=12),
                                ft.Text(f"{editor['yt_subscribers']} Subs", color="#10B981", size=11),
                            ], spacing=2),
                        ], alignment=ft.MainAxisAlignment.SPACE_AROUND)
                    ),
                    ft.Container(height=10),
                    ft.Text("Fixed Transparent Rate Cards:", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=13),
                    ft.Row([
                        ft.Container(
                            bgcolor="#1E293B", padding=8, border_radius=8, expand=True,
                            content=ft.Column([
                                ft.Text("Reel / Short", color="#94A3B8", size=11),
                                ft.Text(f"₹{editor['rate_reel']}", color="#F59E0B", weight=ft.FontWeight.BOLD, size=14),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2)
                        ),
                        ft.Container(width=8),
                        ft.Container(
                            bgcolor="#1E293B", padding=8, border_radius=8, expand=True,
                            content=ft.Column([
                                ft.Text("Cinematic", color="#94A3B8", size=11),
                                ft.Text(f"₹{editor['rate_cinematic']}", color="#F59E0B", weight=ft.FontWeight.BOLD, size=14),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2)
                        ),
                        ft.Container(width=8),
                        ft.Container(
                            bgcolor="#1E293B", padding=8, border_radius=8, expand=True,
                            content=ft.Column([
                                ft.Text("Commercial", color="#94A3B8", size=11),
                                ft.Text(f"₹{editor['rate_commercial']}", color="#F59E0B", weight=ft.FontWeight.BOLD, size=14),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2)
                        ),
                    ]),
                    ft.Container(height=12),
                    ft.FilledButton(
                        "Book with Escrow Protection",
                        icon=ft.Icons.VERIFIED_USER_ROUNDED,
                        style=ft.ButtonStyle(bgcolor="#10B981", color=ft.Colors.WHITE),
                        on_click=lambda _: [close_dialog(dlg), open_order_dialog(editor)]
                    )
                ], tight=True)
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda _: close_dialog(dlg))
            ]
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    # -------------------------------------------------------------
    # CUSTOM ORDER & ESCROW CHECKOUT DIALOG
    # -------------------------------------------------------------
    def open_order_dialog(editor):
        selected_project = ft.Ref[ft.Dropdown]()
        raw_video_input = ft.TextField(
            label="Raw Video Link / Cloud Drive", 
            hint_text="Drive/Dropbox link or attach clips",
            color=ft.Colors.WHITE,
            border_color="#334155"
        )
        notes_input = ft.TextField(
            label="Editing Instructions & Audio Style",
            hint_text="e.g. Add aggressive bass sync, glow on beats, 9:16 vertical",
            multiline=True,
            min_lines=2,
            color=ft.Colors.WHITE,
            border_color="#334155"
        )
        
        apply_coins_switch = ft.Switch(
            label=f"Redeem 100 Coins for ₹10 Discount (Balance: {user_state['coins']})",
            value=True if user_state["coins"] >= 100 else False,
            active_color="#F59E0B"
        )

        total_price_text = ft.Text(f"Total: ₹{editor['rate_reel'] - 10}", color="#10B981", size=16, weight=ft.FontWeight.BOLD)

        def on_price_update(e):
            base = editor["rate_reel"]
            if selected_project.current and selected_project.current.value:
                if "Cinematic" in selected_project.current.value:
                    base = editor["rate_cinematic"]
                elif "Commercial" in selected_project.current.value:
                    base = editor["rate_commercial"]
            discount = 10 if apply_coins_switch.value and user_state["coins"] >= 100 else 0
            final_amt = max(0, base - discount)
            total_price_text.value = f"Total: ₹{final_amt} (₹{discount} Coin Discount)"
            page.update()

        apply_coins_switch.on_change = on_price_update

        def confirm_escrow_payment(upi_app_name: str):
            discount = 10 if apply_coins_switch.value and user_state["coins"] >= 100 else 0
            if discount > 0:
                user_state["coins"] -= 100
                coins_badge_text.value = f"{user_state['coins']} Coins"
                wallet_coins_text.value = str(user_state["coins"])

            new_order = {
                "order_id": f"ORD-{len(user_state['active_orders']) + 9483}",
                "editor_name": editor["name"],
                "project_type": selected_project.current.value or "Instagram Reel",
                "status": "In Escrow Safe Protection",
                "amount": total_price_text.value.split(" ")[1],
                "discount": discount,
                "coins_used": 100 if discount else 0,
                "eta": editor["delivery_time"],
                "created_at": "Just Now"
            }
            user_state["active_orders"].insert(0, new_order)
            refresh_orders_view()
            close_dialog(order_dlg)
            show_snackbar(f"🛡️ Payment safely placed in Escrow via {upi_app_name}! Editor notified.", "#10B981")

        order_dlg = ft.AlertDialog(
            bgcolor="#161F30",
            title=ft.Row([
                ft.Icon(ft.Icons.SECURITY_ROUNDED, color="#10B981"),
                ft.Text("Escrow Safe Checkout", color=ft.Colors.WHITE, size=17, weight=ft.FontWeight.BOLD),
            ]),
            content=ft.Container(
                width=340,
                content=ft.Column([
                    ft.Text(f"Hire: {editor['name']}", color="#06B6D4", weight=ft.FontWeight.BOLD),
                    ft.Dropdown(
                        ref=selected_project,
                        label="Project Type",
                        value=f"Reel / Short (₹{editor['rate_reel']})",
                        options=[
                            ft.dropdown.Option(f"Reel / Short (₹{editor['rate_reel']})"),
                            ft.dropdown.Option(f"Cinematic (₹{editor['rate_cinematic']})"),
                            ft.dropdown.Option(f"Commercial (₹{editor['rate_commercial']})"),
                        ],
                        on_select=on_price_update,
                        color=ft.Colors.WHITE,
                        border_color="#334155"
                    ),
                    raw_video_input,
                    notes_input,
                    apply_coins_switch,
                    ft.Container(
                        bgcolor="#0B0F19",
                        padding=10,
                        border_radius=8,
                        content=ft.Column([
                            total_price_text,
                            ft.Text("🛡️ Escrow Protection: Payment is held safe and only transferred to the editor after you approve the delivered reel.", color="#94A3B8", size=11),
                        ], spacing=4)
                    ),
                    ft.Container(height=4),
                    ft.Text("Direct 1-Tap UPI Intent Redirect:", color=ft.Colors.WHITE, size=12, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        ft.FilledButton("GPay", style=ft.ButtonStyle(bgcolor="#1E293B", color="#4285F4"), on_click=lambda _: confirm_escrow_payment("Google Pay")),
                        ft.FilledButton("PhonePe", style=ft.ButtonStyle(bgcolor="#1E293B", color="#6739B7"), on_click=lambda _: confirm_escrow_payment("PhonePe")),
                        ft.FilledButton("Paytm", style=ft.ButtonStyle(bgcolor="#1E293B", color="#00BAF2"), on_click=lambda _: confirm_escrow_payment("Paytm UPI")),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                ], tight=True, spacing=10)
            ),
            actions=[
                ft.TextButton("Cancel", on_click=lambda _: close_dialog(order_dlg))
            ]
        )
        page.overlay.append(order_dlg)
        order_dlg.open = True
        page.update()

    # -------------------------------------------------------------
    # CREATE CUSTOM TEMPLATE MODAL
    # -------------------------------------------------------------
    def open_create_template_dialog(e):
        title_in = ft.TextField(label="Template / Effect Name", hint_text="e.g. Cyberpunk Glow 2026", color=ft.Colors.WHITE, border_color="#334155")
        app_in = ft.Dropdown(
            label="Preset Target App",
            value="CapCut",
            options=[ft.dropdown.Option("CapCut"), ft.dropdown.Option("VN App"), ft.dropdown.Option("Alight Motion")],
            color=ft.Colors.WHITE, border_color="#334155"
        )
        url_in = ft.TextField(label="Preset Cloud / Deep Link URL", hint_text="https://...", color=ft.Colors.WHITE, border_color="#334155")
        
        def save_custom_tpl(ev):
            if not title_in.value or not url_in.value:
                show_snackbar("Please fill title and link!", "#EF4444")
                return
            new_tpl = {
                "id": f"custom_{len(TEMPLATES_DATA) + 1}",
                "title": title_in.value,
                "category": "Glow FX",
                "app_target": app_in.value,
                "author": user_state["name"],
                "likes": "1",
                "uses": "1",
                "duration": "15s",
                "music": "Custom Audio Track",
                "qr_link": url_in.value,
                "description": "User created custom preset with dynamic SnapCode QR.",
                "guide_steps": [
                    "1. Scan user QR code.",
                    "2. Open in video editor.",
                    "3. Replace placeholder clips with your raw video."
                ]
            }
            TEMPLATES_DATA.insert(0, new_tpl)
            refresh_templates_view()
            close_dialog(create_dlg)
            show_snackbar("🎉 Custom Smart QR Template created!", "#10B981")

        create_dlg = ft.AlertDialog(
            bgcolor="#161F30",
            title=ft.Row([
                ft.Icon(ft.Icons.ADD_LINK_ROUNDED, color="#8B5CF6"),
                ft.Text("Create SnapCode QR", color=ft.Colors.WHITE, size=17, weight=ft.FontWeight.BOLD),
            ]),
            content=ft.Container(
                width=320,
                content=ft.Column([
                    ft.Text("Turn your CapCut or VN preset into a 1-tap scannable SnapCode QR for your audience.", color="#94A3B8", size=12),
                    title_in,
                    app_in,
                    url_in,
                    ft.FilledButton("Generate & Publish QR", style=ft.ButtonStyle(bgcolor="#8B5CF6", color=ft.Colors.WHITE), on_click=save_custom_tpl)
                ], tight=True, spacing=10)
            ),
            actions=[
                ft.TextButton("Cancel", on_click=lambda _: close_dialog(create_dlg))
            ]
        )
        page.overlay.append(create_dlg)
        create_dlg.open = True
        page.update()

    # -------------------------------------------------------------
    # TAB 1: QR TEMPLATES & TUTORIAL ENGINE
    # -------------------------------------------------------------
    templates_list_col = ft.Column(spacing=14, scroll=ft.ScrollMode.ADAPTIVE, expand=True)

    def render_template_card(tpl):
        return ft.Container(
            bgcolor="#161F30",
            padding=14,
            border_radius=12,
            border=ft.Border.all(1, "#1E293B"),
            content=ft.Column([
                # Top Tag & Author
                ft.Row([
                    ft.Container(
                        bgcolor="#2E1065" if tpl["app_target"] == "CapCut" else "#083344",
                        padding=ft.Padding.symmetric(horizontal=8, vertical=3),
                        border_radius=6,
                        content=ft.Text(f"{tpl['app_target']} Preset", color="#C084FC" if tpl["app_target"] == "CapCut" else "#22D3EE", size=11, weight=ft.FontWeight.BOLD)
                    ),
                    ft.Container(
                        bgcolor="#1E293B",
                        padding=ft.Padding.symmetric(horizontal=8, vertical=3),
                        border_radius=6,
                        content=ft.Text(f"⏱️ {tpl['duration']}", color="#94A3B8", size=11)
                    ),
                    ft.Row([
                        ft.Icon(ft.Icons.FAVORITE_ROUNDED, color="#EC4899", size=14),
                        ft.Text(tpl["likes"], color="#94A3B8", size=11),
                    ], spacing=2)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Container(height=4),
                # Title & Description
                ft.Text(tpl["title"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=15),
                ft.Text(tpl["description"], color="#94A3B8", size=12, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                ft.Container(height=2),
                ft.Row([
                    ft.Icon(ft.Icons.MUSIC_NOTE_ROUNDED, color="#F59E0B", size=14),
                    ft.Text(tpl["music"], color="#F59E0B", size=11, weight=ft.FontWeight.W_500),
                    ft.Container(width=10),
                    ft.Text(f"By {tpl['author']}", color="#64748B", size=11),
                ]),
                ft.Container(height=8),
                # Action Buttons
                ft.Row([
                    ft.OutlinedButton(
                        "30-Sec Guide",
                        icon=ft.Icons.PLAY_ARROW_ROUNDED,
                        style=ft.ButtonStyle(color="#06B6D4", side=ft.BorderSide(1, "#06B6D4")),
                        on_click=lambda _, t=tpl: open_guide_dialog(t),
                        expand=True,
                    ),
                    ft.FilledButton(
                        "1-Tap QR Code",
                        icon=ft.Icons.QR_CODE_2_ROUNDED,
                        style=ft.ButtonStyle(bgcolor="#8B5CF6", color=ft.Colors.WHITE),
                        on_click=lambda _, t=tpl: open_qr_dialog(t),
                        expand=True,
                    ),
                ], spacing=10)
            ], spacing=4)
        )

    def refresh_templates_view(category: str = "All"):
        templates_list_col.controls.clear()
        filtered = [t for t in TEMPLATES_DATA if category == "All" or t["category"] == category]
        for tpl in filtered:
            templates_list_col.controls.append(render_template_card(tpl))
        page.update()

    # Category Chips
    categories = ["All", "Glow FX", "Velocity", "Beat Sync", "Color Grading", "3D Transitions", "Anime FX"]
    cat_row = ft.Row(scroll=ft.ScrollMode.ADAPTIVE, spacing=8)
    for cat in categories:
        def on_cat_click(e, c=cat):
            refresh_templates_view(c)
        cat_row.controls.append(
            ft.TextButton(
                cat,
                style=ft.ButtonStyle(color=ft.Colors.WHITE, bgcolor="#1E293B"),
                on_click=on_cat_click
            )
        )

    templates_tab_content = ft.Container(
        padding=16,
        content=ft.Column([
            ft.Row([
                ft.Column([
                    ft.Text("Smart QR Template Engine", color=ft.Colors.WHITE, size=18, weight=ft.FontWeight.BOLD),
                    ft.Text("Direct CapCut & VN App 1-Tap Presets", color="#94A3B8", size=12),
                ], spacing=2),
                ft.IconButton(
                    icon=ft.Icons.ADD_ROUNDED,
                    icon_color=ft.Colors.WHITE,
                    bgcolor="#8B5CF6",
                    tooltip="Create Custom SnapCode QR",
                    on_click=open_create_template_dialog
                )
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=6),
            cat_row,
            ft.Container(height=8),
            templates_list_col
        ], expand=True)
    )

    # -------------------------------------------------------------
    # TAB 2: HYPERLOCAL RADAR MAP & EDITOR FINDER
    # -------------------------------------------------------------
    editors_list_col = ft.Column(spacing=12, scroll=ft.ScrollMode.ADAPTIVE, expand=True)
    radius_slider_val_text = ft.Text(f"Radius: {current_radius} km", color="#06B6D4", weight=ft.FontWeight.BOLD, size=13)

    def render_editor_card(ed):
        return ft.Container(
            bgcolor="#161F30",
            padding=14,
            border_radius=12,
            border=ft.Border.all(1, "#1E293B"),
            content=ft.Column([
                ft.Row([
                    ft.CircleAvatar(foreground_image_src=ed["avatar"], radius=24),
                    ft.Container(width=10),
                    ft.Column([
                        ft.Row([
                            ft.Text(ed["name"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=14),
                            ft.Container(
                                bgcolor="#064E3B", padding=ft.Padding.symmetric(horizontal=6, vertical=2), border_radius=4,
                                content=ft.Text("Verified", color="#34D399", size=10, weight=ft.FontWeight.BOLD)
                            )
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Row([
                            ft.Icon(ft.Icons.NEAR_ME_ROUNDED, color="#06B6D4", size=13),
                            ft.Text(f"{ed.get('distance_km', 2.0)} km nearby", color="#06B6D4", size=12, weight=ft.FontWeight.W_500),
                            ft.Container(width=8),
                            ft.Icon(ft.Icons.STAR_ROUNDED, color="#F59E0B", size=13),
                            ft.Text(f"{ed['rating']} ({ed['reviews_count']})", color="#F59E0B", size=12),
                        ]),
                    ], spacing=2, expand=True)
                ]),
                ft.Container(height=6),
                ft.Text(ed["bio"], color="#94A3B8", size=12, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                ft.Container(height=6),
                # Rate Card Pills
                ft.Row([
                    ft.Container(
                        bgcolor="#0B0F19", padding=ft.Padding.symmetric(horizontal=10, vertical=5), border_radius=6,
                        content=ft.Text(f"Reel: ₹{ed['rate_reel']}", color="#F8FAFC", size=11, weight=ft.FontWeight.BOLD)
                    ),
                    ft.Container(
                        bgcolor="#0B0F19", padding=ft.Padding.symmetric(horizontal=10, vertical=5), border_radius=6,
                        content=ft.Text(f"Cinematic: ₹{ed['rate_cinematic']}", color="#F8FAFC", size=11, weight=ft.FontWeight.BOLD)
                    ),
                    ft.Container(
                        bgcolor="#0B0F19", padding=ft.Padding.symmetric(horizontal=10, vertical=5), border_radius=6,
                        content=ft.Text(f"⚡ {ed['delivery_time']}", color="#10B981", size=11)
                    ),
                ], spacing=6),
                ft.Container(height=8),
                # Action buttons
                ft.Row([
                    ft.OutlinedButton(
                        "Portfolio & Stats",
                        icon=ft.Icons.PERM_MEDIA_ROUNDED,
                        style=ft.ButtonStyle(color="#8B5CF6", side=ft.BorderSide(1, "#8B5CF6")),
                        on_click=lambda _, e=ed: open_editor_profile(e),
                        expand=True,
                    ),
                    ft.FilledButton(
                        "Hire with Escrow",
                        icon=ft.Icons.SHIELD_ROUNDED,
                        style=ft.ButtonStyle(bgcolor="#10B981", color=ft.Colors.WHITE),
                        on_click=lambda _, e=ed: open_order_dialog(e),
                        expand=True,
                    ),
                ], spacing=8)
            ], spacing=4)
        )

    def refresh_editors_view():
        editors_list_col.controls.clear()
        filtered = filter_editors_by_radius(
            EDITORS_DATA, 
            user_coords=DEFAULT_USER_LOCATION, 
            max_radius_km=current_radius, 
            specialty_tag=selected_specialty
        )
        if not filtered:
            editors_list_col.controls.append(
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    padding=20,
                    content=ft.Text("Is radius me koi editor nahi mila. Radius slider badhaiye (10 km).", color="#94A3B8", size=13)
                )
            )
        else:
            for ed in filtered:
                editors_list_col.controls.append(render_editor_card(ed))
        page.update()

    def on_radius_changed(e):
        nonlocal current_radius
        current_radius = round(e.control.value, 1)
        radius_slider_val_text.value = f"Radius: {current_radius} km"
        refresh_editors_view()

    # Radar Visual Widget Simulation
    radar_visual = ft.Container(
        height=130,
        bgcolor="#0B0F19",
        border_radius=12,
        border=ft.Border.all(1, "#1E293B"),
        padding=10,
        content=ft.Stack([
            # Radar concentric rings
            ft.Container(
                alignment=ft.Alignment(0, 0),
                content=ft.Container(width=110, height=110, border_radius=55, border=ft.Border.all(1, "#1E293B"))
            ),
            ft.Container(
                alignment=ft.Alignment(0, 0),
                content=ft.Container(width=70, height=70, border_radius=35, border=ft.Border.all(1, "#334155"))
            ),
            # Center user pin
            ft.Container(
                alignment=ft.Alignment(0, 0),
                content=ft.Icon(ft.Icons.MY_LOCATION_ROUNDED, color="#06B6D4", size=20)
            ),
            # Surrounding editor pins
            ft.Container(alignment=ft.Alignment(-0.4, -0.4), content=ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, color="#8B5CF6", size=18)),
            ft.Container(alignment=ft.Alignment(0.5, -0.3), content=ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, color="#10B981", size=18)),
            ft.Container(alignment=ft.Alignment(-0.6, 0.4), content=ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, color="#F59E0B", size=18)),
            ft.Container(alignment=ft.Alignment(0.3, 0.5), content=ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, color="#EC4899", size=18)),
            # Live Status Text
            ft.Container(
                alignment=ft.Alignment(-0.9, -0.85),
                content=ft.Row([
                    ft.Container(width=8, height=8, bgcolor="#10B981", border_radius=4),
                    ft.Text("Radar Active • Geopy GPS Connected", color="#10B981", size=10, weight=ft.FontWeight.BOLD),
                ], spacing=6)
            ),
        ])
    )

    radar_tab_content = ft.Container(
        padding=16,
        content=ft.Column([
            ft.Row([
                ft.Column([
                    ft.Text("Hyperlocal Radar Map", color=ft.Colors.WHITE, size=18, weight=ft.FontWeight.BOLD),
                    ft.Text("Nearby 2 km - 10 km Verified Freelance Editors", color="#94A3B8", size=12),
                ], spacing=2),
                radius_slider_val_text,
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            radar_visual,
            ft.Row([
                ft.Text("Radius Search:", color="#94A3B8", size=12),
                ft.Slider(
                    min=2.0,
                    max=10.0,
                    divisions=8,
                    value=current_radius,
                    active_color="#06B6D4",
                    on_change=on_radius_changed,
                    expand=True,
                ),
                ft.Text("10 km", color="#94A3B8", size=12),
            ]),
            editors_list_col
        ], expand=True)
    )

    # -------------------------------------------------------------
    # TAB 3: ORDERS & ESCROW PROTECTION SAFETY
    # -------------------------------------------------------------
    orders_list_col = ft.Column(spacing=12, scroll=ft.ScrollMode.ADAPTIVE, expand=True)

    def refresh_orders_view():
        orders_list_col.controls.clear()
        if not user_state["active_orders"]:
            orders_list_col.controls.append(
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    padding=30,
                    content=ft.Column([
                        ft.Icon(ft.Icons.ASSIGNMENT_TURNED_IN_ROUNDED, color="#64748B", size=48),
                        ft.Text("No orders placed yet.", color="#94A3B8", size=14),
                        ft.Text("Radar tab par jakar nearby editor hire karein!", color="#64748B", size=12),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                )
            )
        else:
            for ord_item in user_state["active_orders"]:
                def approve_delivery(e, o=ord_item):
                    o["status"] = "✅ Completed & Escrow Released"
                    refresh_orders_view()
                    show_snackbar("🤝 Video approved! Escrow funds released to editor.", "#10B981")

                is_active = "Escrow" in ord_item["status"]
                
                orders_list_col.controls.append(
                    ft.Container(
                        bgcolor="#161F30",
                        padding=14,
                        border_radius=12,
                        border=ft.Border.all(1, "#10B981" if is_active else "#334155"),
                        content=ft.Column([
                            ft.Row([
                                ft.Container(
                                    bgcolor="#0F766E", padding=ft.Padding.symmetric(horizontal=8, vertical=3), border_radius=4,
                                    content=ft.Text(ord_item["order_id"], color=ft.Colors.WHITE, size=11, weight=ft.FontWeight.BOLD)
                                ),
                                ft.Container(
                                    bgcolor="#064E3B" if is_active else "#1E293B", padding=ft.Padding.symmetric(horizontal=8, vertical=3), border_radius=4,
                                    content=ft.Text(ord_item["status"], color="#34D399" if is_active else "#94A3B8", size=11, weight=ft.FontWeight.BOLD)
                                )
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            ft.Container(height=4),
                            ft.Text(f"Editor: {ord_item['editor_name']}", color=ft.Colors.WHITE, size=14, weight=ft.FontWeight.BOLD),
                            ft.Text(f"Project: {ord_item['project_type']}", color="#94A3B8", size=12),
                            ft.Row([
                                ft.Text(f"Amount: ₹{ord_item['amount']}", color="#F59E0B", weight=ft.FontWeight.BOLD, size=13),
                                ft.Text(f"Coins Discount: ₹{ord_item['discount']}", color="#10B981", size=12),
                                ft.Text(f"ETA: {ord_item['eta']}", color="#06B6D4", size=12),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            ft.Container(height=6),
                            # Escrow visual state
                            ft.Container(
                                bgcolor="#0B0F19",
                                padding=8,
                                border_radius=6,
                                content=ft.Row([
                                    ft.Icon(ft.Icons.LOCK_CLOCK_ROUNDED if is_active else ft.Icons.CHECK_CIRCLE_ROUNDED, color="#10B981", size=16),
                                    ft.Text(
                                        "Escrow Safe: Funds held securely. Releasing upon your approval." if is_active else "Order fulfilled and released.",
                                        color="#94A3B8", size=11, expand=True
                                    )
                                ])
                            ),
                            ft.Container(height=4),
                            ft.FilledButton(
                                "Approve Reel & Release Payment" if is_active else "Order Closed",
                                icon=ft.Icons.CHECK_ROUNDED,
                                disabled=not is_active,
                                style=ft.ButtonStyle(bgcolor="#10B981" if is_active else "#334155", color=ft.Colors.WHITE),
                                on_click=approve_delivery,
                            ) if is_active else ft.Container()
                        ], spacing=4)
                    )
                )
        page.update()

    orders_tab_content = ft.Container(
        padding=16,
        content=ft.Column([
            ft.Row([
                ft.Column([
                    ft.Text("Escrow Protection & Orders", color=ft.Colors.WHITE, size=18, weight=ft.FontWeight.BOLD),
                    ft.Text("100% Risk-Free Freelance Hiring", color="#94A3B8", size=12),
                ], spacing=2),
                ft.Icon(ft.Icons.VERIFIED_USER_ROUNDED, color="#10B981", size=28)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=8),
            # Escrow Security Card
            ft.Container(
                bgcolor="#064E3B",
                padding=12,
                border_radius=10,
                content=ft.Row([
                    ft.Icon(ft.Icons.SHIELD_ROUNDED, color="#34D399", size=24),
                    ft.Container(width=8),
                    ft.Column([
                        ft.Text("SnapCode FX Escrow Guarantee", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=13),
                        ft.Text("Aapka payment editor ko tabhi release hota hai jab aap final video quality se 100% satisfy hote hain.", color="#A7F3D0", size=11),
                    ], spacing=2, expand=True)
                ])
            ),
            ft.Container(height=10),
            orders_list_col
        ], expand=True)
    )

    # -------------------------------------------------------------
    # TAB 4: WALLET, REFERRALS & USER PROFILE
    # -------------------------------------------------------------
    wallet_coins_text = ft.Text(str(user_state["coins"]), color="#F59E0B", size=32, weight=ft.FontWeight.BOLD)
    discount_equivalent_text = ft.Text(f"₹{user_state['coins'] // 10} Direct Discount Value", color="#10B981", size=14, weight=ft.FontWeight.W_500)

    def copy_referral(e):
        show_snackbar(f"Referral code copied: {user_state['referral_code']}! Share with friends to earn 500 Coins.", "#8B5CF6")

    wallet_tab_content = ft.Container(
        padding=16,
        expand=True,
        content=ft.Column([
            # Profile Card
            ft.Container(
                bgcolor="#161F30",
                padding=16,
                border_radius=12,
                content=ft.Row([
                    ft.CircleAvatar(foreground_image_src=user_state["avatar"], radius=26),
                    ft.Container(width=10),
                    ft.Column([
                        ft.Text(user_state["name"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=16),
                        ft.Text(user_state["email"], color="#94A3B8", size=12),
                        ft.Row([
                            ft.Container(
                                bgcolor="#2E1065", padding=ft.Padding.symmetric(horizontal=8, vertical=2), border_radius=4,
                                content=ft.Text("Creator Tier Pro", color="#C084FC", size=10, weight=ft.FontWeight.BOLD)
                            ),
                            ft.Container(
                                bgcolor="#064E3B", padding=ft.Padding.symmetric(horizontal=8, vertical=2), border_radius=4,
                                content=ft.Text("UPI Verified", color="#34D399", size=10, weight=ft.FontWeight.BOLD)
                            )
                        ], spacing=6)
                    ], spacing=2, expand=True)
                ])
            ),
            ft.Container(height=12),
            # Gamified Coins Balance Card
            ft.Container(
                bgcolor="#161F30",
                padding=18,
                border_radius=14,
                border=ft.Border.all(1, "#F59E0B"),
                content=ft.Column([
                    ft.Row([
                        ft.Text("Gamified Coin Wallet", color=ft.Colors.WHITE, size=15, weight=ft.FontWeight.BOLD),
                        ft.Icon(ft.Icons.MONETIZATION_ON_ROUNDED, color="#F59E0B", size=24),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Container(height=4),
                    ft.Row([
                        wallet_coins_text,
                        ft.Text("SnapCoins", color="#F59E0B", size=16, weight=ft.FontWeight.W_500),
                    ], alignment=ft.MainAxisAlignment.START),
                    discount_equivalent_text,
                    ft.Container(height=10),
                    # Daily login button
                    ft.FilledButton(
                        "Claim 50 Daily Login Coins" if not user_state.get("daily_claimed") else "✅ 50 Daily Coins Claimed",
                        icon=ft.Icons.CARD_GIFTCARD_ROUNDED,
                        style=ft.ButtonStyle(bgcolor="#F59E0B" if not user_state.get("daily_claimed") else "#334155", color=ft.Colors.BLACK if not user_state.get("daily_claimed") else ft.Colors.WHITE),
                        on_click=claim_daily_bonus,
                    )
                ], spacing=4)
            ),
            ft.Container(height=12),
            # Economy Stats Card (Slide 7)
            ft.Container(
                bgcolor="#161F30",
                padding=14,
                border_radius=12,
                content=ft.Column([
                    ft.Text("Gamified Coins & Referral Economy", color=ft.Colors.WHITE, size=14, weight=ft.FontWeight.BOLD),
                    ft.Container(height=6),
                    ft.Row([
                        ft.Container(
                            bgcolor="#0B0F19", padding=10, border_radius=8, expand=True,
                            content=ft.Column([
                                ft.Text("50", color="#8B5CF6", size=18, weight=ft.FontWeight.BOLD),
                                ft.Text("Coins / Daily Login", color="#94A3B8", size=11),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                        ),
                        ft.Container(width=6),
                        ft.Container(
                            bgcolor="#0B0F19", padding=10, border_radius=8, expand=True,
                            content=ft.Column([
                                ft.Text("100 = ₹10", color="#F59E0B", size=18, weight=ft.FontWeight.BOLD),
                                ft.Text("Direct Discount", color="#94A3B8", size=11),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                        ),
                        ft.Container(width=6),
                        ft.Container(
                            bgcolor="#0B0F19", padding=10, border_radius=8, expand=True,
                            content=ft.Column([
                                ft.Text("500", color="#10B981", size=18, weight=ft.FontWeight.BOLD),
                                ft.Text("Coins / Referral", color="#94A3B8", size=11),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                        ),
                    ]),
                    ft.Container(height=8),
                    # Referral sharing
                    ft.Container(
                        bgcolor="#1E293B",
                        padding=10,
                        border_radius=8,
                        content=ft.Row([
                            ft.Column([
                                ft.Text("Your Referral Code:", color="#94A3B8", size=11),
                                ft.Text(user_state["referral_code"], color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=14),
                            ], spacing=2),
                            ft.FilledButton("Copy & Share", icon=ft.Icons.SHARE_ROUNDED, style=ft.ButtonStyle(bgcolor="#8B5CF6", color=ft.Colors.WHITE), on_click=copy_referral)
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                    )
                ], spacing=4)
            ),
            ft.Container(height=12),
            # Pitch Deck Credits (Slide 1 & 12)
            ft.Container(
                bgcolor="#0B0F19",
                padding=14,
                border_radius=12,
                border=ft.Border.all(1, "#1E293B"),
                content=ft.Column([
                    ft.Row([
                        ft.Icon(ft.Icons.TERMINAL_ROUNDED, color="#8B5CF6", size=18),
                        ft.Text("SnapCode FX • Built with Python & Flet", color=ft.Colors.WHITE, size=13, weight=ft.FontWeight.BOLD),
                    ]),
                    ft.Text("Created & Developed by Sunil", color="#06B6D4", size=12, weight=ft.FontWeight.W_500),
                    ft.Text("Smart QR Video Templates & Hyperlocal Freelance Editor Marketplace. Ready for Live APK Demo.", color="#64748B", size=11),
                ], spacing=4)
            )
        ], spacing=6, scroll=ft.ScrollMode.ADAPTIVE, expand=True)
    )

    # -------------------------------------------------------------
    # MAIN NAVIGATION CONTROLLER
    # -------------------------------------------------------------
    main_content_area = ft.Container(content=templates_tab_content, expand=True)

    def on_nav_change(e):
        idx = e.control.selected_index
        if idx == 0:
            main_content_area.content = templates_tab_content
        elif idx == 1:
            main_content_area.content = radar_tab_content
            refresh_editors_view()
        elif idx == 2:
            main_content_area.content = orders_tab_content
            refresh_orders_view()
        elif idx == 3:
            main_content_area.content = wallet_tab_content
        page.update()

    nav_bar = ft.NavigationBar(
        selected_index=0,
        bgcolor="#0B0F19",
        indicator_color="#2E1065",
        on_change=on_nav_change,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.QR_CODE_ROUNDED, label="Templates"),
            ft.NavigationBarDestination(icon=ft.Icons.RADAR_ROUNDED, label="Radar Map"),
            ft.NavigationBarDestination(icon=ft.Icons.SECURITY_ROUNDED, label="Escrow"),
            ft.NavigationBarDestination(icon=ft.Icons.WALLET_ROUNDED, label="Wallet"),
        ]
    )

    # Top App Header
    top_header = ft.Container(
        bgcolor="#161F30",
        padding=ft.Padding.symmetric(horizontal=16, vertical=12),
        border=ft.Border.only(bottom=ft.BorderSide(1, "#1E293B")),
        content=ft.Row([
            ft.Row([
                ft.Container(
                    bgcolor="#8B5CF6",
                    width=32,
                    height=32,
                    border_radius=8,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Icon(ft.Icons.AUTO_AWESOME_ROUNDED, color=ft.Colors.WHITE, size=18)
                ),
                ft.Container(width=8),
                ft.Column([
                    ft.Text("SnapCode FX", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=16),
                    ft.Text("Smart QR & Freelance Radar", color="#94A3B8", size=10),
                ], spacing=0)
            ]),
            ft.Container(
                bgcolor="#0B0F19",
                padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                border_radius=16,
                border=ft.Border.all(1, "#F59E0B"),
                content=ft.Row([
                    ft.Icon(ft.Icons.MONETIZATION_ON_ROUNDED, color="#F59E0B", size=16),
                    coins_badge_text,
                ], spacing=4),
                on_click=claim_daily_bonus,
                tooltip="Tap to claim daily coins bonus"
            )
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    )

    # Assemble Main Page
    page.add(
        ft.Column([
            top_header,
            main_content_area,
            nav_bar,
        ], expand=True, spacing=0)
    )

    # Initial view load
    refresh_templates_view()
    refresh_editors_view()
    refresh_orders_view()

if __name__ == "__main__":
    import sys
    print("🚀 Launching SnapCode FX Mobile App...")
    if "--web" in sys.argv or "--browser" in sys.argv:
        ft.run(main, view=ft.AppView.WEB_BROWSER, port=8550)
    else:
        try:
            ft.run(main)
        except Exception as err:
            print(f"⚠️ Desktop window notice ({err}). Switching automatically to Web View...")
            ft.run(main, view=ft.AppView.WEB_BROWSER, port=8550)

