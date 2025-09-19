const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("Certificate", function () {
  let certificate;
  let owner;
  let addr1;
  let addr2;

  beforeEach(async function () {
    [owner, addr1, addr2] = await ethers.getSigners();
    
    const Certificate = await ethers.getContractFactory("Certificate");
    certificate = await Certificate.deploy();
    await certificate.deployed();
  });

  describe("Deployment", function () {
    it("Should set the right owner", async function () {
      expect(await certificate.owner()).to.equal(owner.address);
    });

    it("Should have correct name and symbol", async function () {
      expect(await certificate.name()).to.equal("ProofOfSkillCertificate");
      expect(await certificate.symbol()).to.equal("POSC");
    });
  });

  describe("Minting", function () {
    it("Should mint a new certificate", async function () {
      const submissionHash = ethers.utils.keccak256(ethers.utils.toUtf8Bytes("test-submission-1"));
      const tokenURI = "https://example.com/certificate/1";
      
      await expect(certificate.mintCertificate(addr1.address, tokenURI, submissionHash))
        .to.emit(certificate, "Transfer")
        .withArgs(ethers.constants.AddressZero, addr1.address, 1);
      
      expect(await certificate.ownerOf(1)).to.equal(addr1.address);
      expect(await certificate.tokenURI(1)).to.equal(tokenURI);
      expect(await certificate.getSubmissionHash(1)).to.equal(submissionHash);
    });

    it("Should fail to mint a certificate with duplicate submission hash", async function () {
      const submissionHash = ethers.utils.keccak256(ethers.utils.toUtf8Bytes("test-submission-1"));
      const tokenURI = "https://example.com/certificate/1";
      
      // Mint first certificate
      await certificate.mintCertificate(addr1.address, tokenURI, submissionHash);
      
      // Attempt to mint second certificate with same submission hash
      await expect(certificate.mintCertificate(addr2.address, tokenURI, submissionHash))
        .to.be.revertedWith("Certificate already exists for this submission");
    });

    it("Should allow querying certificate by submission hash", async function () {
      const submissionHash = ethers.utils.keccak256(ethers.utils.toUtf8Bytes("test-submission-1"));
      const tokenURI = "https://example.com/certificate/1";
      
      await certificate.mintCertificate(addr1.address, tokenURI, submissionHash);
      
      expect(await certificate.hasCertificate(submissionHash)).to.be.true;
      expect(await certificate.getTokenIdForSubmission(submissionHash)).to.equal(1);
    });

    it("Should only allow owner to mint certificates", async function () {
      const submissionHash = ethers.utils.keccak256(ethers.utils.toUtf8Bytes("test-submission-1"));
      const tokenURI = "https://example.com/certificate/1";
      
      await expect(certificate.connect(addr1).mintCertificate(addr2.address, tokenURI, submissionHash))
        .to.be.revertedWith("Ownable: caller is not the owner");
    });
  });
});