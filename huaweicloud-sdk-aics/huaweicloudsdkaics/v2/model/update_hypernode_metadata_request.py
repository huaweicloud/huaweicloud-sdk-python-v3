# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateHypernodeMetadataRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hypernode_id': 'str',
        'body': 'UpdateHypernodeMetadataRequestBody'
    }

    attribute_map = {
        'hypernode_id': 'hypernode_id',
        'body': 'body'
    }

    def __init__(self, hypernode_id=None, body=None):
        r"""UpdateHypernodeMetadataRequest

        The model defined in huaweicloud sdk

        :param hypernode_id: **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_id: str
        :param body: Body of the UpdateHypernodeMetadataRequest
        :type body: :class:`huaweicloudsdkaics.v2.UpdateHypernodeMetadataRequestBody`
        """
        
        

        self._hypernode_id = None
        self._body = None
        self.discriminator = None

        self.hypernode_id = hypernode_id
        if body is not None:
            self.body = body

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this UpdateHypernodeMetadataRequest.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_id of this UpdateHypernodeMetadataRequest.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this UpdateHypernodeMetadataRequest.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_id: The hypernode_id of this UpdateHypernodeMetadataRequest.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def body(self):
        r"""Gets the body of this UpdateHypernodeMetadataRequest.

        :return: The body of this UpdateHypernodeMetadataRequest.
        :rtype: :class:`huaweicloudsdkaics.v2.UpdateHypernodeMetadataRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateHypernodeMetadataRequest.

        :param body: The body of this UpdateHypernodeMetadataRequest.
        :type body: :class:`huaweicloudsdkaics.v2.UpdateHypernodeMetadataRequestBody`
        """
        self._body = body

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
        if not isinstance(other, UpdateHypernodeMetadataRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
