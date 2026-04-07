import { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';

import { fetchPosts } from '../features/postsSlice';

export default function Feed() {
  const dispatch = useDispatch();
  const posts = useSelector((s) => s.posts.items);

  useEffect(() => {
    dispatch(fetchPosts());
  }, [dispatch]);

  return (
    <div className="mx-auto max-w-lg p-2">
      {posts.map((post) => (
        <article key={post.id} className="mb-3 rounded-2xl bg-neutral-900 p-3">
          <p className="text-sm text-neutral-300">@{post.user}</p>
          <p>{post.caption}</p>
          <p className="text-xs text-neutral-400">❤ {post.likes_count} · 💬 {post.comments_count}</p>
        </article>
      ))}
    </div>
  );
}
