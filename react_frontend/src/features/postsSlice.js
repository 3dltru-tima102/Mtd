import { createAsyncThunk, createSlice } from '@reduxjs/toolkit';
import api from '../services/api';

export const fetchPosts = createAsyncThunk('posts/fetch', async () => {
  const { data } = await api.get('/posts/');
  return data.results || data;
});

const postsSlice = createSlice({
  name: 'posts',
  initialState: { items: [] },
  reducers: {},
  extraReducers: (builder) => {
    builder.addCase(fetchPosts.fulfilled, (state, action) => {
      state.items = action.payload;
    });
  },
});

export default postsSlice.reducer;
