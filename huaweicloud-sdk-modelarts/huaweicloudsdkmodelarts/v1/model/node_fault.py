# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeFault:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'code': 'str',
        'anomaly_name': 'str'
    }

    attribute_map = {
        'code': 'code',
        'anomaly_name': 'anomalyName'
    }

    def __init__(self, code=None, anomaly_name=None):
        r"""NodeFault

        The model defined in huaweicloud sdk

        :param code: **参数解释**：故障码
        :type code: str
        :param anomaly_name: **参数解释**：故障实例名称
        :type anomaly_name: str
        """
        
        

        self._code = None
        self._anomaly_name = None
        self.discriminator = None

        if code is not None:
            self.code = code
        if anomaly_name is not None:
            self.anomaly_name = anomaly_name

    @property
    def code(self):
        r"""Gets the code of this NodeFault.

        **参数解释**：故障码

        :return: The code of this NodeFault.
        :rtype: str
        """
        return self._code

    @code.setter
    def code(self, code):
        r"""Sets the code of this NodeFault.

        **参数解释**：故障码

        :param code: The code of this NodeFault.
        :type code: str
        """
        self._code = code

    @property
    def anomaly_name(self):
        r"""Gets the anomaly_name of this NodeFault.

        **参数解释**：故障实例名称

        :return: The anomaly_name of this NodeFault.
        :rtype: str
        """
        return self._anomaly_name

    @anomaly_name.setter
    def anomaly_name(self, anomaly_name):
        r"""Sets the anomaly_name of this NodeFault.

        **参数解释**：故障实例名称

        :param anomaly_name: The anomaly_name of this NodeFault.
        :type anomaly_name: str
        """
        self._anomaly_name = anomaly_name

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
        if not isinstance(other, NodeFault):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
