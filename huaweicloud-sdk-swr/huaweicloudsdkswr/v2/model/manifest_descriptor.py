# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ManifestDescriptor:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'media_type': 'str',
        'size': 'int',
        'digest': 'str'
    }

    attribute_map = {
        'media_type': 'mediaType',
        'size': 'size',
        'digest': 'digest'
    }

    def __init__(self, media_type=None, size=None, digest=None):
        r"""ManifestDescriptor

        The model defined in huaweicloud sdk

        :param media_type: 被引用对象的MIME类型
        :type media_type: str
        :param size: 被引用对象的大小，单位为字节
        :type size: int
        :param digest: 被引用对象的摘要
        :type digest: str
        """
        
        

        self._media_type = None
        self._size = None
        self._digest = None
        self.discriminator = None

        if media_type is not None:
            self.media_type = media_type
        if size is not None:
            self.size = size
        if digest is not None:
            self.digest = digest

    @property
    def media_type(self):
        r"""Gets the media_type of this ManifestDescriptor.

        被引用对象的MIME类型

        :return: The media_type of this ManifestDescriptor.
        :rtype: str
        """
        return self._media_type

    @media_type.setter
    def media_type(self, media_type):
        r"""Sets the media_type of this ManifestDescriptor.

        被引用对象的MIME类型

        :param media_type: The media_type of this ManifestDescriptor.
        :type media_type: str
        """
        self._media_type = media_type

    @property
    def size(self):
        r"""Gets the size of this ManifestDescriptor.

        被引用对象的大小，单位为字节

        :return: The size of this ManifestDescriptor.
        :rtype: int
        """
        return self._size

    @size.setter
    def size(self, size):
        r"""Sets the size of this ManifestDescriptor.

        被引用对象的大小，单位为字节

        :param size: The size of this ManifestDescriptor.
        :type size: int
        """
        self._size = size

    @property
    def digest(self):
        r"""Gets the digest of this ManifestDescriptor.

        被引用对象的摘要

        :return: The digest of this ManifestDescriptor.
        :rtype: str
        """
        return self._digest

    @digest.setter
    def digest(self, digest):
        r"""Sets the digest of this ManifestDescriptor.

        被引用对象的摘要

        :param digest: The digest of this ManifestDescriptor.
        :type digest: str
        """
        self._digest = digest

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ManifestDescriptor):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
