import { configureStore } from '@reduxjs/toolkit';

import auth from './authSlice';
import posts from './postsSlice';
import chats from './chatsSlice';
import notifications from './notificationsSlice';

export const store = configureStore({
  reducer: {
    auth,
    posts,
    chats,
    notifications,
  },
});
