# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchUpgradeErrorResponse:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_id': 'str',
        'failure_reason': 'str'
    }

    attribute_map = {
        'instance_id': 'instance_id',
        'failure_reason': 'failure_reason'
    }

    def __init__(self, instance_id=None, failure_reason=None):
        r"""BatchUpgradeErrorResponse

        The model defined in huaweicloud sdk

        :param instance_id: 实例ID。
        :type instance_id: str
        :param failure_reason: 下发失败原因。
        :type failure_reason: str
        """
        
        

        self._instance_id = None
        self._failure_reason = None
        self.discriminator = None

        if instance_id is not None:
            self.instance_id = instance_id
        if failure_reason is not None:
            self.failure_reason = failure_reason

    @property
    def instance_id(self):
        r"""Gets the instance_id of this BatchUpgradeErrorResponse.

        实例ID。

        :return: The instance_id of this BatchUpgradeErrorResponse.
        :rtype: str
        """
        return self._instance_id

    @instance_id.setter
    def instance_id(self, instance_id):
        r"""Sets the instance_id of this BatchUpgradeErrorResponse.

        实例ID。

        :param instance_id: The instance_id of this BatchUpgradeErrorResponse.
        :type instance_id: str
        """
        self._instance_id = instance_id

    @property
    def failure_reason(self):
        r"""Gets the failure_reason of this BatchUpgradeErrorResponse.

        下发失败原因。

        :return: The failure_reason of this BatchUpgradeErrorResponse.
        :rtype: str
        """
        return self._failure_reason

    @failure_reason.setter
    def failure_reason(self, failure_reason):
        r"""Sets the failure_reason of this BatchUpgradeErrorResponse.

        下发失败原因。

        :param failure_reason: The failure_reason of this BatchUpgradeErrorResponse.
        :type failure_reason: str
        """
        self._failure_reason = failure_reason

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
        if not isinstance(other, BatchUpgradeErrorResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
