from langchain_services.chain import chain


class QAChain:

    @staticmethod
    def ask(context, question):

        response = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        return response