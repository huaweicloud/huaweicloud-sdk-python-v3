# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowInferServiceExecutionRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'service_id': 'str',
        'instance_group': 'str',
        'instance_name': 'str',
        'pod_name': 'str'
    }

    attribute_map = {
        'service_id': 'service_id',
        'instance_group': 'instance_group',
        'instance_name': 'instance_name',
        'pod_name': 'pod_name'
    }

    def __init__(self, service_id=None, instance_group=None, instance_name=None, pod_name=None):
        r"""ShowInferServiceExecutionRequest

        The model defined in huaweicloud sdk

        :param service_id: **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中service_id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。
        :type service_id: str
        :param instance_group: **参数解释：** 部署ID，在[创建服务](CreateInferService.xml)后会自动生成部署的名称，也可以通过[查询服务部署实例列表](ListInferDeploymentInstances.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 部署ID。 **默认取值：** 不涉及。
        :type instance_group: str
        :param instance_name: **参数解释：** 实例名，在[创建服务](CreateInferService.xml)后由用户填写，也可以通过[查询服务部署实例列表](ListInferDeploymentInstances.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type instance_name: str
        :param pod_name: **参数解释：** Pod实例的名字，在[创建服务](CreateInferService.xml)后由K8S自动生成，也可以通过[查询服务部署的pod的列表](ListInferDeploymentPods.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type pod_name: str
        """
        
        

        self._service_id = None
        self._instance_group = None
        self._instance_name = None
        self._pod_name = None
        self.discriminator = None

        self.service_id = service_id
        self.instance_group = instance_group
        self.instance_name = instance_name
        self.pod_name = pod_name

    @property
    def service_id(self):
        r"""Gets the service_id of this ShowInferServiceExecutionRequest.

        **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中service_id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。

        :return: The service_id of this ShowInferServiceExecutionRequest.
        :rtype: str
        """
        return self._service_id

    @service_id.setter
    def service_id(self, service_id):
        r"""Sets the service_id of this ShowInferServiceExecutionRequest.

        **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中service_id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。

        :param service_id: The service_id of this ShowInferServiceExecutionRequest.
        :type service_id: str
        """
        self._service_id = service_id

    @property
    def instance_group(self):
        r"""Gets the instance_group of this ShowInferServiceExecutionRequest.

        **参数解释：** 部署ID，在[创建服务](CreateInferService.xml)后会自动生成部署的名称，也可以通过[查询服务部署实例列表](ListInferDeploymentInstances.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 部署ID。 **默认取值：** 不涉及。

        :return: The instance_group of this ShowInferServiceExecutionRequest.
        :rtype: str
        """
        return self._instance_group

    @instance_group.setter
    def instance_group(self, instance_group):
        r"""Sets the instance_group of this ShowInferServiceExecutionRequest.

        **参数解释：** 部署ID，在[创建服务](CreateInferService.xml)后会自动生成部署的名称，也可以通过[查询服务部署实例列表](ListInferDeploymentInstances.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 部署ID。 **默认取值：** 不涉及。

        :param instance_group: The instance_group of this ShowInferServiceExecutionRequest.
        :type instance_group: str
        """
        self._instance_group = instance_group

    @property
    def instance_name(self):
        r"""Gets the instance_name of this ShowInferServiceExecutionRequest.

        **参数解释：** 实例名，在[创建服务](CreateInferService.xml)后由用户填写，也可以通过[查询服务部署实例列表](ListInferDeploymentInstances.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The instance_name of this ShowInferServiceExecutionRequest.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this ShowInferServiceExecutionRequest.

        **参数解释：** 实例名，在[创建服务](CreateInferService.xml)后由用户填写，也可以通过[查询服务部署实例列表](ListInferDeploymentInstances.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param instance_name: The instance_name of this ShowInferServiceExecutionRequest.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def pod_name(self):
        r"""Gets the pod_name of this ShowInferServiceExecutionRequest.

        **参数解释：** Pod实例的名字，在[创建服务](CreateInferService.xml)后由K8S自动生成，也可以通过[查询服务部署的pod的列表](ListInferDeploymentPods.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The pod_name of this ShowInferServiceExecutionRequest.
        :rtype: str
        """
        return self._pod_name

    @pod_name.setter
    def pod_name(self, pod_name):
        r"""Sets the pod_name of this ShowInferServiceExecutionRequest.

        **参数解释：** Pod实例的名字，在[创建服务](CreateInferService.xml)后由K8S自动生成，也可以通过[查询服务部署的pod的列表](ListInferDeploymentPods.xml)获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param pod_name: The pod_name of this ShowInferServiceExecutionRequest.
        :type pod_name: str
        """
        self._pod_name = pod_name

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
        if not isinstance(other, ShowInferServiceExecutionRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
