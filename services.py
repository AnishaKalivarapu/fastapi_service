from model import input_text,metadata_input,metadata_output,output_text,StatusType
import uuid

async def processed_text(request:input_text)->output_text:
    mockresults={
      "operation1": f"operation1 will be performed after llm is integrated",
      "operation2": f"operation1 will be performed after llm is integrated",
      "operation3": f"operation1 will be performed after llm is integrated"

    }

    return output_text(
        request_id=str(uuid.uuid4()),
        operation=request.operation,
        result=mockresults[request.operation],
        status= StatusType.success )







async def metadata_outputservice(request:metadata_input)->metadata_output:  #gives meta response based on the user query input
    text=request.text

    words=text.split()

    sentences=[s.strip() for s in text.replace("!",".").replace("?",".").split(".") if s.strip()]


    sentences_count=len(sentences)
    word_count=len(words)
    char_count=len(text)
    nospace_charcount=len(text.replace(" ",""))
    return metadata_output(
        wordcount=word_count,
        charcount=char_count,
        nospace_charcount=nospace_charcount,
        sentence_count=sentences_count,
        status=StatusType.success)
