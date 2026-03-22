
#if java is not usefull, please repace tokenizer.tokenize() to tokenize()
def tokenize(captions_for_image):
    PUNCTUATIONS = ["''", "'", "``", "`", "-LRB-", "-RRB-", "-LCB-", "-RCB-", \
                    ".", "?", "!", ",", ":", "-", "--", "...", ";"]

    # ======================================================
    # prepare data for PTB Tokenizer
    # ======================================================
    final_tokenized_captions_for_image = {}
    image_id = [k for k, v in captions_for_image.items() for _ in range(len(v))]
    sentences=[]
    for i in range(len(image_id)):
        for k, v in captions_for_image.items():
            for c in v:
                sentences.append(c['caption'])


    # print('image_id',image_id[0],len(image_id))
    # print('sentences',sentences[1])

    # ======================================================
    # create dictionary for tokenized captions
    # ======================================================
    for k, line in zip(image_id, sentences):
        if not k in final_tokenized_captions_for_image:
            final_tokenized_captions_for_image[k] = []
        tokenized_caption = ' '.join([w for w in line.rstrip().split(' ') \
                                      if w not in PUNCTUATIONS])
        final_tokenized_captions_for_image[k].append(tokenized_caption)

    return final_tokenized_captions_for_image