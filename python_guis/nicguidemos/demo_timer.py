from nicegui import ui


@ui.page("/timer_demo")
def timerdemo():
    slider = ui.slider(min=1, max=10, value=1)
    timer = ui.timer(0.1, lambda: slider.set_value(slider.value + 0.1))
    timer.active = False

    def activate_timer():
        timer.active = not (timer.active)
        if timer.active:
            activeBtn.set_text("Deactivate")
            activeBtn.color = "red"
        else:
            activeBtn.set_text("Activate")
            activeBtn.color = "blue"
    activeBtn = ui.button(
        'Activate', on_click=activate_timer)
    # cancelBtn = ui.button('Cancel', on_click=lambda: timer.cancel())


ui.run()
