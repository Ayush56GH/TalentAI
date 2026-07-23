from langchain_services.hf_client import client
from langchain_services.prompt_builder import prompt


class ChatService:

    @staticmethod
    def ask(question, context):

        messages = prompt.invoke({

            "question": question,

            "context": context

        })

        response = client.chat.completions.create(

            model="Qwen/Qwen2.5-7B-Instruct",

            messages=[

                {

                    "role": m.type,

                    "content": m.content

                }

                for m in messages.messages

            ],

            max_tokens=512

        )

        return response.choices[0].message.content