1️⃣ The Tree — Nested Comments Design
How are nested comments modeled?

I used an Adjacency List model by adding a self-referential foreign key on the Comment model.

parent = models.ForeignKey(
    "self",
    null=True,
    blank=True,
    on_delete=models.CASCADE,
    related_name="replies"
)


Each comment can optionally point to another comment as its parent, allowing unlimited nesting (similar to Reddit).

How are comments fetched efficiently (no N+1)?

Instead of recursively querying the database, I:

Fetch all comments for a post in a single query

Use select_related("author") to avoid extra queries

Build the nested tree in memory

comments = (
    Comment.objects
    .filter(post=post)
    .select_related("author")
    .order_by("created_at")
)


I then convert the flat list into a tree using a parent-child mapping.

This approach guarantees:

✅ 1 SQL query, regardless of nesting depth

✅ No recursive database calls

✅ Excellent performance for large threads

2️⃣ The Math — Leaderboard (Last 24 Hours)
Requirement

Show Top 5 users

Count only karma earned in the last 24 hours

❌ Do NOT store daily karma on the User model

Solution

I introduced a KarmaTransaction model that records every karma-earning event with a timestamp.

Leaderboard is calculated dynamically using aggregation:

from datetime import timedelta
from django.utils.timezone import now
from django.db.models import Sum

last_24h = now() - timedelta(hours=24)

leaderboard = (
    KarmaTransaction.objects
    .filter(created_at__gte=last_24h)
    .values("user__id", "user__username")
    .annotate(total_karma=Sum("points"))
    .order_by("-total_karma")[:5]
)

Why this works well

✅ Fully dynamic (no cached or stored totals)

✅ Correct across time windows

✅ Single optimized query

✅ Easy to reason about and debug

3️⃣ The AI Audit — Catching and Fixing AI Mistakes
AI Suggestion (Problematic)

While using AI assistance, it suggested:

Recursive database queries to fetch nested comments

Storing “daily_karma” as a field on the User model

Both approaches were inefficient or incorrect:

Recursive DB queries would cause N+1 issues

Storing daily karma violates the requirement and makes time-based logic fragile

My Fix

Replaced recursive DB queries with:

One flat query

In-memory tree construction

Replaced cached karma fields with:

A transaction-based history model

Dynamic aggregation for leaderboard

This ensured:

Correctness under load

Clean data integrity

Compliance with all constraints

4️⃣ Concurrency & Data Integrity (Bonus Explanation)

Likes are protected using a database-level unique constraint

Like creation + karma creation are wrapped in transaction.atomic()

Race conditions safely resolve via IntegrityError

This prevents:

Double likes

Karma inflation

Partial writes

✅ Summary

Nested comments: adjacency list + in-memory tree

Performance: no N+1 queries anywhere

Leaderboard: dynamic, time-based aggregation

AI usage: assisted but carefully audited and corrected

