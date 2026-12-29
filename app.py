import gradio as gr
import db
import service

db.init_db()


def handle_register(name: str, content: str):
    msg = service.register_activity(name, content)
    table = service.get_quota_table()
    return msg, table


def handle_refresh():
    return service.get_quota_table()


def handle_cancel(reg_id: str):
    msg = service.cancel_registration(reg_id)
    table = service.get_quota_table()
    return msg, table


with gr.Blocks(title="AI 社團活動報名系統") as demo:
    gr.Markdown("# AI 社團活動報名系統")
    gr.Markdown("使用說明：請輸入姓名與想報名的社團及人數（每次 1–5 人），系統將自動為您登記。")

    with gr.Tab("報名"):
        name_input = gr.Textbox(label="姓名", placeholder="請輸入您的姓名")
        content_input = gr.Textbox(
            label="報名內容",
            placeholder="例如：我想報名吉他社，我們 2 個人",
            lines=2,
        )
        reg_btn = gr.Button("送出報名", variant="primary")
        reg_output = gr.Textbox(label="報名結果", interactive=False)

    with gr.Tab("各社團名額"):
        refresh_btn = gr.Button("重新整理名額")
        quota_table = gr.Dataframe(
            headers=["社團", "已報名人數", "剩餘名額"],
            value=service.get_quota_table(),
            interactive=False,
        )

    with gr.Tab("取消報名"):
        cancel_id_input = gr.Textbox(label="報名編號", placeholder="請輸入數字編號，例如：1")
        cancel_btn = gr.Button("確認取消", variant="stop")
        cancel_output = gr.Textbox(label="取消結果", interactive=False)

    reg_btn.click(
        fn=handle_register,
        inputs=[name_input, content_input],
        outputs=[reg_output, quota_table],
    )
    refresh_btn.click(
        fn=handle_refresh,
        inputs=[],
        outputs=[quota_table],
    )
    cancel_btn.click(
        fn=handle_cancel,
        inputs=[cancel_id_input],
        outputs=[cancel_output, quota_table],
    )

if __name__ == "__main__":
    demo.launch()
