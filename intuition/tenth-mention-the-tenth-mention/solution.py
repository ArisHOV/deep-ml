def about(times, page_length, average_length, enough):
    # times: how often the word appears on the page
    # page_length: words on this page, average_length: words on an average page
    # enough: after about this many mentions (on an average page) more barely matter
    # return 0 to 1: how much the page is about the word
    if times <= 0 or page_length <= 0 or average_length <= 0:
        return 0.0
    
    alpha = enough * (page_length / average_length)
    
    return 1 / (1 + alpha / times)
