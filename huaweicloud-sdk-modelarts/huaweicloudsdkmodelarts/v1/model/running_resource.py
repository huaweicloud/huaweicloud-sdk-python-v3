# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RunningResource:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'infer': 'Value',
        'notebook': 'Value',
        'train': 'Value',
        'warm_up_task': 'Value',
        'x_infer': 'Value',
        'rl': 'Value',
        'sum': 'Value'
    }

    attribute_map = {
        'infer': 'infer',
        'notebook': 'notebook',
        'train': 'train',
        'warm_up_task': 'warmUpTask',
        'x_infer': 'x-infer',
        'rl': 'rl',
        'sum': 'sum'
    }

    def __init__(self, infer=None, notebook=None, train=None, warm_up_task=None, x_infer=None, rl=None, sum=None):
        r"""RunningResource

        The model defined in huaweicloud sdk

        :param infer: 
        :type infer: :class:`huaweicloudsdkmodelarts.v1.Value`
        :param notebook: 
        :type notebook: :class:`huaweicloudsdkmodelarts.v1.Value`
        :param train: 
        :type train: :class:`huaweicloudsdkmodelarts.v1.Value`
        :param warm_up_task: 
        :type warm_up_task: :class:`huaweicloudsdkmodelarts.v1.Value`
        :param x_infer: 
        :type x_infer: :class:`huaweicloudsdkmodelarts.v1.Value`
        :param rl: 
        :type rl: :class:`huaweicloudsdkmodelarts.v1.Value`
        :param sum: 
        :type sum: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        
        

        self._infer = None
        self._notebook = None
        self._train = None
        self._warm_up_task = None
        self._x_infer = None
        self._rl = None
        self._sum = None
        self.discriminator = None

        if infer is not None:
            self.infer = infer
        if notebook is not None:
            self.notebook = notebook
        if train is not None:
            self.train = train
        if warm_up_task is not None:
            self.warm_up_task = warm_up_task
        if x_infer is not None:
            self.x_infer = x_infer
        if rl is not None:
            self.rl = rl
        if sum is not None:
            self.sum = sum

    @property
    def infer(self):
        r"""Gets the infer of this RunningResource.

        :return: The infer of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._infer

    @infer.setter
    def infer(self, infer):
        r"""Sets the infer of this RunningResource.

        :param infer: The infer of this RunningResource.
        :type infer: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._infer = infer

    @property
    def notebook(self):
        r"""Gets the notebook of this RunningResource.

        :return: The notebook of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._notebook

    @notebook.setter
    def notebook(self, notebook):
        r"""Sets the notebook of this RunningResource.

        :param notebook: The notebook of this RunningResource.
        :type notebook: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._notebook = notebook

    @property
    def train(self):
        r"""Gets the train of this RunningResource.

        :return: The train of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._train

    @train.setter
    def train(self, train):
        r"""Sets the train of this RunningResource.

        :param train: The train of this RunningResource.
        :type train: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._train = train

    @property
    def warm_up_task(self):
        r"""Gets the warm_up_task of this RunningResource.

        :return: The warm_up_task of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._warm_up_task

    @warm_up_task.setter
    def warm_up_task(self, warm_up_task):
        r"""Sets the warm_up_task of this RunningResource.

        :param warm_up_task: The warm_up_task of this RunningResource.
        :type warm_up_task: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._warm_up_task = warm_up_task

    @property
    def x_infer(self):
        r"""Gets the x_infer of this RunningResource.

        :return: The x_infer of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._x_infer

    @x_infer.setter
    def x_infer(self, x_infer):
        r"""Sets the x_infer of this RunningResource.

        :param x_infer: The x_infer of this RunningResource.
        :type x_infer: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._x_infer = x_infer

    @property
    def rl(self):
        r"""Gets the rl of this RunningResource.

        :return: The rl of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._rl

    @rl.setter
    def rl(self, rl):
        r"""Sets the rl of this RunningResource.

        :param rl: The rl of this RunningResource.
        :type rl: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._rl = rl

    @property
    def sum(self):
        r"""Gets the sum of this RunningResource.

        :return: The sum of this RunningResource.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        return self._sum

    @sum.setter
    def sum(self, sum):
        r"""Sets the sum of this RunningResource.

        :param sum: The sum of this RunningResource.
        :type sum: :class:`huaweicloudsdkmodelarts.v1.Value`
        """
        self._sum = sum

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
        if not isinstance(other, RunningResource):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
