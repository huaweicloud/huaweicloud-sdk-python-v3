# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class VpcsData:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'inbound_endpoint_count': 'int',
        'outbound_endpoint_count': 'int'
    }

    attribute_map = {
        'id': 'id',
        'inbound_endpoint_count': 'inbound_endpoint_count',
        'outbound_endpoint_count': 'outbound_endpoint_count'
    }

    def __init__(self, id=None, inbound_endpoint_count=None, outbound_endpoint_count=None):
        r"""VpcsData

        The model defined in huaweicloud sdk

        :param id: **参数解释：** VPC的ID。 **取值范围：** 不涉及。
        :type id: str
        :param inbound_endpoint_count: **参数解释：** VPC下入站终端节点的数量。 **取值范围：** 不涉及。
        :type inbound_endpoint_count: int
        :param outbound_endpoint_count: **参数解释：** VPC下出站终端节点的数量。 **取值范围：** 不涉及。
        :type outbound_endpoint_count: int
        """
        
        

        self._id = None
        self._inbound_endpoint_count = None
        self._outbound_endpoint_count = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if inbound_endpoint_count is not None:
            self.inbound_endpoint_count = inbound_endpoint_count
        if outbound_endpoint_count is not None:
            self.outbound_endpoint_count = outbound_endpoint_count

    @property
    def id(self):
        r"""Gets the id of this VpcsData.

        **参数解释：** VPC的ID。 **取值范围：** 不涉及。

        :return: The id of this VpcsData.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this VpcsData.

        **参数解释：** VPC的ID。 **取值范围：** 不涉及。

        :param id: The id of this VpcsData.
        :type id: str
        """
        self._id = id

    @property
    def inbound_endpoint_count(self):
        r"""Gets the inbound_endpoint_count of this VpcsData.

        **参数解释：** VPC下入站终端节点的数量。 **取值范围：** 不涉及。

        :return: The inbound_endpoint_count of this VpcsData.
        :rtype: int
        """
        return self._inbound_endpoint_count

    @inbound_endpoint_count.setter
    def inbound_endpoint_count(self, inbound_endpoint_count):
        r"""Sets the inbound_endpoint_count of this VpcsData.

        **参数解释：** VPC下入站终端节点的数量。 **取值范围：** 不涉及。

        :param inbound_endpoint_count: The inbound_endpoint_count of this VpcsData.
        :type inbound_endpoint_count: int
        """
        self._inbound_endpoint_count = inbound_endpoint_count

    @property
    def outbound_endpoint_count(self):
        r"""Gets the outbound_endpoint_count of this VpcsData.

        **参数解释：** VPC下出站终端节点的数量。 **取值范围：** 不涉及。

        :return: The outbound_endpoint_count of this VpcsData.
        :rtype: int
        """
        return self._outbound_endpoint_count

    @outbound_endpoint_count.setter
    def outbound_endpoint_count(self, outbound_endpoint_count):
        r"""Sets the outbound_endpoint_count of this VpcsData.

        **参数解释：** VPC下出站终端节点的数量。 **取值范围：** 不涉及。

        :param outbound_endpoint_count: The outbound_endpoint_count of this VpcsData.
        :type outbound_endpoint_count: int
        """
        self._outbound_endpoint_count = outbound_endpoint_count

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
        if not isinstance(other, VpcsData):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
