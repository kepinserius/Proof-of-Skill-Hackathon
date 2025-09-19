const { ethers } = require("hardhat");

async function main() {
  const [owner] = await ethers.getSigners();
  
  // TODO: Replace with your deployed contract address
  const certificateAddress = process.env.CONTRACT_ADDRESS || "YOUR_CONTRACT_ADDRESS_HERE";
  
  // TODO: Replace with recipient address
  const recipientAddress = process.env.RECIPIENT_ADDRESS || "RECIPIENT_WALLET_ADDRESS";
  
  // TODO: Replace with actual token URI (IPFS CID)
  const tokenURI = process.env.TOKEN_URI || "ipfs://QmYourCertificateMetadataCID";
  
  // TODO: Replace with actual submission hash
  const submissionHash = ethers.utils.keccak256(ethers.utils.toUtf8Bytes("sample-submission-id"));
  
  const Certificate = await ethers.getContractFactory("Certificate");
  const certificate = Certificate.attach(certificateAddress);
  
  console.log("Minting certificate to:", recipientAddress);
  
  try {
    const tx = await certificate.mintCertificate(recipientAddress, tokenURI, submissionHash);
    const receipt = await tx.wait();
    
    console.log("Certificate minted successfully!");
    console.log("Transaction hash:", receipt.transactionHash);
    
    // Get the token ID from the event
    const transferEvent = receipt.events?.find((event) => event.event === "Transfer");
    const tokenId = transferEvent?.args?.tokenId;
    
    if (tokenId) {
      console.log("Token ID:", tokenId.toString());
      console.log("Token URI:", await certificate.tokenURI(tokenId));
    }
  } catch (error) {
    console.error("Error minting certificate:", error.message);
  }
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });