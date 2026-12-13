import webview

if __name__ == '__main__':
    win = webview.create_window(
        "红果短剧Windows版",
        "https://www.hongguoduanju.com/",
        width=1100,
        height=700
    )

    webview.start(icon="icon.ico")
