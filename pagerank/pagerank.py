import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    pages = list(corpus.keys())
    probs = dict.fromkeys(pages,0)
    links = corpus[page]
    link_prob = damping_factor / len(links) if len(links) != 0 else 0
    page_prob = (1 - damping_factor) / len(pages)
    for page in pages:
        probs[page] = page_prob
        if page in links:
            probs[page] += link_prob
    return probs


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    pages = list(corpus.keys())
    page_rank = dict.fromkeys(pages,0)
    sample = random.choice(pages)
    for i in range(n):
        page_rank[sample] += 1
        sample = random.choices(pages,list(transition_model(corpus,sample,damping_factor).values()))[0]
    for page in pages:
        times = page_rank[page]
        page_rank[page] = times / n
    return page_rank


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    pages = list(corpus.keys())
    page_count = len(pages)
    page_rank = dict.fromkeys(pages,1 / page_count)
    is_changed = True
    while is_changed:
        is_changed = False
        new_rank = dict()
        for outer in pages:
            sum = 0
            for inner in pages:
                num_links = len(corpus[inner])
                if num_links == 0:
                    sum += page_rank[inner] / page_count
                elif outer in corpus[inner]:
                    sum += page_rank[inner] / num_links
            new_rank[outer] = (1 - damping_factor) / page_count + damping_factor * sum
            if abs(new_rank[outer] - page_rank[outer]) > 0.001:
                is_changed = True
        page_rank = new_rank.copy()
    return page_rank



if __name__ == "__main__":
    main()
