from nicegui import ui


@ui.page('/')
async def index():
    button = ui.button('click me')
    badge = ui.badge('0')
    label = ui.label('can click')
    for i in range(1, 11):
        await button.clicked()
        badge.set_text("{0}".format(i))
    label.set_text('clicked finish')
ui.run()
