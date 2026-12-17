# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SupabaseEipConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'public_ip_id': 'str',
        'public_ip_address': 'str'
    }

    attribute_map = {
        'public_ip_id': 'public_ip_id',
        'public_ip_address': 'public_ip_address'
    }

    def __init__(self, public_ip_id=None, public_ip_address=None):
        r"""SupabaseEipConfig

        The model defined in huaweicloud sdk

        :param public_ip_id: 弹性公网IP ID（UUID）。
        :type public_ip_id: str
        :param public_ip_address: 弹性公网IP地址。
        :type public_ip_address: str
        """
        
        

        self._public_ip_id = None
        self._public_ip_address = None
        self.discriminator = None

        self.public_ip_id = public_ip_id
        self.public_ip_address = public_ip_address

    @property
    def public_ip_id(self):
        r"""Gets the public_ip_id of this SupabaseEipConfig.

        弹性公网IP ID（UUID）。

        :return: The public_ip_id of this SupabaseEipConfig.
        :rtype: str
        """
        return self._public_ip_id

    @public_ip_id.setter
    def public_ip_id(self, public_ip_id):
        r"""Sets the public_ip_id of this SupabaseEipConfig.

        弹性公网IP ID（UUID）。

        :param public_ip_id: The public_ip_id of this SupabaseEipConfig.
        :type public_ip_id: str
        """
        self._public_ip_id = public_ip_id

    @property
    def public_ip_address(self):
        r"""Gets the public_ip_address of this SupabaseEipConfig.

        弹性公网IP地址。

        :return: The public_ip_address of this SupabaseEipConfig.
        :rtype: str
        """
        return self._public_ip_address

    @public_ip_address.setter
    def public_ip_address(self, public_ip_address):
        r"""Sets the public_ip_address of this SupabaseEipConfig.

        弹性公网IP地址。

        :param public_ip_address: The public_ip_address of this SupabaseEipConfig.
        :type public_ip_address: str
        """
        self._public_ip_address = public_ip_address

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
        if not isinstance(other, SupabaseEipConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
