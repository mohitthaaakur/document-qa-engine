from pathlib import Path
from sentence_transformers import SentenceTransformer
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_PATH = Path(__file__).parent
SOURCE_PATH = BASE_PATH / 'sourceFiles'
# Extracting data from all files in a list


def retrievingData():
    data = {}
    for names in SOURCE_PATH.iterdir():
        with open(names, 'r') as files:
            data[names.name] = files.read().split('#')
    return data


# data = extracted info from files
data = retrievingData()

# splitting chunks from data


def splittingChunks(data):
    chunk_data = []
    id_count = 1
    for files, info in data.items():
        formatted_data = []
        for value in info:
            if value != '':
                formatted_data.append(value)
        for lines in formatted_data:
            line = lines.split('\n')
            formatted_line = []
            for info in line:
                if info != '':
                    formatted_line.append(info)
            lines_in_str = ','.join(formatted_line[1:])
            embeddings = embedding_model.encode(lines_in_str)
            chunks = {
                'id': id_count,
                'file': files,
                'heading': formatted_line[0].strip(' '),
                'info': lines_in_str,
                'embedding': embeddings
            }
            chunk_data.append(chunks)
            id_count += 1
    return chunk_data


chunks = splittingChunks(data)
# matched_data_score = []

# def searchInChunks(data):
#     question = input('Ask a question: ')
#     keywords = []
#     for words in question.lower().split(' '):
#         if words not in ('in', 'the', 'is', 'who', 'whom', 'whose', 'what', 'which', 'where', 'when', 'why', 'how', 'how',  'many', 'much', 'long', 'often', 'far', 'old', 'come', 'whither', 'whence', 'whereby', 'of', 'are', 'a', 'an', 'and', 'or', 'to', 'on', 'at', 'for', 'with', 'from', 'by', 'about', 'into', 'as', 'it', 'its', 'this', 'that', 'these', 'those', 'i', 'me', 'my', 'we', 'our', 'you', 'your', 'he', 'she', 'they', 'them', 'do', 'does', 'did', 'can', 'could', 'will', 'would', 'should', 'shall', 'may', 'might', 'must', 'am', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'there', 'here', 'then', 'than', 'so', 'if', 'any', 'some', 'tell', 'give', 'get', 'need') and len(words) > 1:
#             keywords.append(words)
#     matched_data = []
#     for info in data:
#         for heading in info:
#             matched_data_score.append({heading: 0})
#     for words in keywords:
#         for info in data:
#             for heading, value in info.items():
#                 for items in value:
#                     for title in matched_data_score:
#                         for name in title:
#                             if words in heading and words not in items:
#                                 if name == heading:
#                                     title[name] += 0.5
#                             elif words in heading and words in items:
#                                 if name == heading:
#                                     title[name] += 2
#                             elif words not in heading and words in items:
#                                 if name == heading:
#                                     title[name] += 1
#                     if words in heading or words in items:
#                         if info in matched_data:
#                             continue
#                         else:
#                             matched_data.append(info)
#     return matched_data

# matched_data = searchInChunks(chunks)

# def getTopThreeMatch(points_data, matched_data):
#     points = []
#     reversed_score_data = []
#     for info in points_data:
#         for title, score in info.items():
#             reversed_score_data.append({score: title})
#             points.append(score)
#     points = sorted(points)
#     points.reverse()
#     top_three_match = []
#     if len(points) > 3:
#         max_points = points[:3]
#     else:
#         max_points = points[:len(points)]
#     for point in max_points:
#         for values in reversed_score_data:
#             if point in values:
#                 for match in matched_data:
#                     if values[point] in match and match not in top_three_match:
#                         top_three_match.append(match)
#                         break
#     return top_three_match

# topChunks = getTopThreeMatch(matched_data_score, matched_data)
# print(topChunks)
