# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateUserDefinedDomainConfigRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'loadbalancer_id': 'str',
        'body': 'UpdateUserDefinedDomainConfigRequestBody'
    }

    attribute_map = {
        'loadbalancer_id': 'loadbalancer_id',
        'body': 'body'
    }

    def __init__(self, loadbalancer_id=None, body=None):
        r"""UpdateUserDefinedDomainConfigRequest

        The model defined in huaweicloud sdk

        :param loadbalancer_id: **参数解释**： 负载均衡器ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type loadbalancer_id: str
        :param body: Body of the UpdateUserDefinedDomainConfigRequest
        :type body: :class:`huaweicloudsdkelb.v3.UpdateUserDefinedDomainConfigRequestBody`
        """
        
        

        self._loadbalancer_id = None
        self._body = None
        self.discriminator = None

        self.loadbalancer_id = loadbalancer_id
        if body is not None:
            self.body = body

    @property
    def loadbalancer_id(self):
        r"""Gets the loadbalancer_id of this UpdateUserDefinedDomainConfigRequest.

        **参数解释**： 负载均衡器ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The loadbalancer_id of this UpdateUserDefinedDomainConfigRequest.
        :rtype: str
        """
        return self._loadbalancer_id

    @loadbalancer_id.setter
    def loadbalancer_id(self, loadbalancer_id):
        r"""Sets the loadbalancer_id of this UpdateUserDefinedDomainConfigRequest.

        **参数解释**： 负载均衡器ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param loadbalancer_id: The loadbalancer_id of this UpdateUserDefinedDomainConfigRequest.
        :type loadbalancer_id: str
        """
        self._loadbalancer_id = loadbalancer_id

    @property
    def body(self):
        r"""Gets the body of this UpdateUserDefinedDomainConfigRequest.

        :return: The body of this UpdateUserDefinedDomainConfigRequest.
        :rtype: :class:`huaweicloudsdkelb.v3.UpdateUserDefinedDomainConfigRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateUserDefinedDomainConfigRequest.

        :param body: The body of this UpdateUserDefinedDomainConfigRequest.
        :type body: :class:`huaweicloudsdkelb.v3.UpdateUserDefinedDomainConfigRequestBody`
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
        if not isinstance(other, UpdateUserDefinedDomainConfigRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
