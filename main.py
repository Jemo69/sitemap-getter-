from usp.tree import  sitemap_tree_for_homepage
def main():
    url ="https://new-portfolio-ten-amber.vercel.app"
    tree = sitemap_tree_for_homepage(url)

    with open(f"jemo.txt", "w") as f:
        for node in tree.all_pages():
            f.write(f"\n{ node.url }\n")


if __name__ == "__main__":
    main()
