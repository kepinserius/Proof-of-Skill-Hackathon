// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/utils/Counters.sol";

contract Certificate is ERC721, ERC721URIStorage, Ownable {
    using Counters for Counters.Counter;
    
    Counters.Counter private _tokenIdCounter;
    
    // Mapping from token ID to submission hash
    mapping(uint256 => bytes32) private _submissionHashes;
    
    // Mapping from submission hash to token ID (to prevent duplicate certificates)
    mapping(bytes32 => uint256) private _submissionToTokenId;
    
    constructor() ERC721("ProofOfSkillCertificate", "POSC") {}
    
    function supportsInterface(bytes4 interfaceId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (bool)
    {
        return super.supportsInterface(interfaceId);
    }
    
    /**
     * @dev Mints a new certificate NFT to the specified address
     * @param to The address to mint the certificate to
     * @param tokenURI The URI containing metadata about the certificate
     * @param submissionHash The hash of the submission (to prevent duplicates)
     */
    function mintCertificate(
        address to,
        string memory tokenURI,
        bytes32 submissionHash
    ) public onlyOwner returns (uint256) {
        // Check if a certificate already exists for this submission
        require(_submissionToTokenId[submissionHash] == 0, "Certificate already exists for this submission");
        
        // Increment token ID counter
        _tokenIdCounter.increment();
        uint256 tokenId = _tokenIdCounter.current();
        
        // Mint the NFT
        _safeMint(to, tokenId);
        
        // Set the token URI
        _setTokenURI(tokenId, tokenURI);
        
        // Store the submission hash
        _submissionHashes[tokenId] = submissionHash;
        _submissionToTokenId[submissionHash] = tokenId;
        
        return tokenId;
    }
    
    /**
     * @dev Returns the submission hash for a given token ID
     * @param tokenId The token ID
     * @return The submission hash
     */
    function getSubmissionHash(uint256 tokenId) public view returns (bytes32) {
        return _submissionHashes[tokenId];
    }
    
    /**
     * @dev Checks if a certificate exists for a given submission hash
     * @param submissionHash The submission hash
     * @return True if a certificate exists, false otherwise
     */
    function hasCertificate(bytes32 submissionHash) public view returns (bool) {
        return _submissionToTokenId[submissionHash] != 0;
    }
    
    /**
     * @dev Returns the token ID for a given submission hash
     * @param submissionHash The submission hash
     * @return The token ID (0 if no certificate exists)
     */
    function getTokenIdForSubmission(bytes32 submissionHash) public view returns (uint256) {
        return _submissionToTokenId[submissionHash];
    }
    
    // The following functions are overrides required by Solidity.
    function _burn(uint256 tokenId) internal override(ERC721, ERC721URIStorage) {
        super._burn(tokenId);
        // Clean up mappings
        bytes32 submissionHash = _submissionHashes[tokenId];
        delete _submissionHashes[tokenId];
        delete _submissionToTokenId[submissionHash];
    }

    function tokenURI(uint256 tokenId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (string memory)
    {
        return super.tokenURI(tokenId);
    }
}