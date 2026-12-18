import { Client, Account } from "node-appwrite";

export default async ({ req, res, log, error }) => {
  try {
    const ownerUserId = process.env.OWNER_USER_ID;
    const jwt = req.headers["x-appwrite-user-jwt"];

    if (!ownerUserId || !jwt) {
      return res.json({ isOwner: false });
    }

    const client = new Client()
      .setEndpoint(process.env.APPWRITE_FUNCTION_API_ENDPOINT)
      .setProject(process.env.APPWRITE_FUNCTION_PROJECT_ID)
      .setJWT(jwt);

    const account = new Account(client);
    const user = await account.get();
    const isOwner = user.$id === ownerUserId;

    return res.json({ isOwner });
  } catch (err) {
    log("Owner check rejected: " + (err?.message || "authentication error"));
    return res.json({ isOwner: false }, 401);
  }
};
