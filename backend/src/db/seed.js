require("dotenv").config();
const { connectDB } = require("./mongoose");
const { Entity }    = require("./models");
const { v4: uuidv4 } = require("uuid");

async function seed() {
  await connectDB();

  // Clear existing
  await Entity.deleteMany({});

  const entities = [
    {
      id:            "ENT-001",
      name:          "PharmaCorp Ltd",
      licenseNumber: "MFG-001",
      licenseStatus: "Active",
      role:          "Manufacturer",
      walletAddress: "0x95FF69381a417F14ae7070FA74bF521106002b74",
      registeredAt:  "2026-04-01T00:00:00.000Z",
      revokedAt:     null,
    },
    {
      id:            "ENT-002",
      name:          "DistribHub Inc",
      licenseNumber: "DIST-001",
      licenseStatus: "Active",
      role:          "Distributor",
      walletAddress: "0x98810a6e6a49C28cf2e5Ce26454d81806006201A",
      registeredAt:  "2026-04-01T00:00:00.000Z",
      revokedAt:     null,
    },
    {
      id:            "ENT-003",
      name:          "RetailMed Co",
      licenseNumber: "RET-001",
      licenseStatus: "Active",
      role:          "Retailer",
      walletAddress: "0xf0CC9483F075abA659fB89d8a9F931C49dd42648",
      registeredAt:  "2026-04-01T00:00:00.000Z",
      revokedAt:     null,
    },
  ];

  await Entity.insertMany(entities);
  console.log("✅ MongoDB seeded with 3 entities");
  process.exit(0);
}

seed().catch(console.error);