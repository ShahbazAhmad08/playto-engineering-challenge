def build_comment_tree(comments):
    """
    Build nested comment tree from flat list
    (NO extra DB queries)
    """
    comment_map = {}
    roots = []

    for comment in comments:
        comment.replies_tree = []
        comment_map[comment.id] = comment

    for comment in comments:
        if comment.parent_id:
            parent = comment_map.get(comment.parent_id)
            if parent:
                parent.replies_tree.append(comment)
        else:
            roots.append(comment)

    return roots
