import os


def retrievingData():
    path = "/home/mohit-thakur/Desktop/RAG /sourceFiles"
    os.chdir(path)
    data = {}
    for names in os.listdir(path):
        with open(names, 'r') as files:
            data[names.lower()] = files.read().lower().split('#')
    return data


data = retrievingData()


def splittingChunks(data):
    chunk_data = []
    for files in data:
        formatted_data = []
        for value in data[files]:
            if value != '':
                formatted_data.append(value)
        for line in formatted_data:
            line = line.split('\n')
            formatted_line = []
            for words in line:
                if words != '':
                    formatted_line.append(words)
            chunks = {}
            chunks[formatted_line[0].strip(' ')] = formatted_line[1:]
            chunk_data.append(chunks)
    return chunk_data


chunks = splittingChunks(data)


def searchInChunks(data):
    question = input('Ask a question: ')
    keywords = []
    for words in question.lower().split(' '):
        if words not in ('in', 'the', 'is', 'who', 'whom', 'whose', 'what', 'which', 'where', 'when', 'why', 'how', 'how',  'many', 'much', 'long', 'often', 'far', 'old', 'come', 'whither', 'whence', 'whereby', 'of'):
            keywords.append(words)
    matched_data = []
    for words in keywords:
        for info in data:
            for heading, value in info.items():
                for items in value:
                    if words in heading and words in items:
                        if info in matched_data:
                            continue
                        else:
                            matched_data.append(info)
    print(matched_data)


searchInChunks(chunks)
