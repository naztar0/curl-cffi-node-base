interface ErrorResponse {
  error: string;
}

type RequestResult<T> = {
  data: T;
  ok: true;
} | {
  data: ErrorResponse;
  ok: false;
}
