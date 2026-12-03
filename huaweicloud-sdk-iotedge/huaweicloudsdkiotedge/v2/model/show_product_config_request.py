# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowProductConfigRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'protocol_type': 'str',
        'limit': 'int',
        'offset': 'int'
    }

    attribute_map = {
        'protocol_type': 'protocol_type',
        'limit': 'limit',
        'offset': 'offset'
    }

    def __init__(self, protocol_type=None, limit=None, offset=None):
        r"""ShowProductConfigRequest

        The model defined in huaweicloud sdk

        :param protocol_type: 协议类型
        :type protocol_type: str
        :param limit: 每页记录数，默认值为10，取值区间为1-1000
        :type limit: int
        :param offset: 查询的起始位置，取值范围为非负整数，默认为0
        :type offset: int
        """
        
        

        self._protocol_type = None
        self._limit = None
        self._offset = None
        self.discriminator = None

        self.protocol_type = protocol_type
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset

    @property
    def protocol_type(self):
        r"""Gets the protocol_type of this ShowProductConfigRequest.

        协议类型

        :return: The protocol_type of this ShowProductConfigRequest.
        :rtype: str
        """
        return self._protocol_type

    @protocol_type.setter
    def protocol_type(self, protocol_type):
        r"""Sets the protocol_type of this ShowProductConfigRequest.

        协议类型

        :param protocol_type: The protocol_type of this ShowProductConfigRequest.
        :type protocol_type: str
        """
        self._protocol_type = protocol_type

    @property
    def limit(self):
        r"""Gets the limit of this ShowProductConfigRequest.

        每页记录数，默认值为10，取值区间为1-1000

        :return: The limit of this ShowProductConfigRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ShowProductConfigRequest.

        每页记录数，默认值为10，取值区间为1-1000

        :param limit: The limit of this ShowProductConfigRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ShowProductConfigRequest.

        查询的起始位置，取值范围为非负整数，默认为0

        :return: The offset of this ShowProductConfigRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ShowProductConfigRequest.

        查询的起始位置，取值范围为非负整数，默认为0

        :param offset: The offset of this ShowProductConfigRequest.
        :type offset: int
        """
        self._offset = offset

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
        if not isinstance(other, ShowProductConfigRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
